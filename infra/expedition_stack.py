"""Secure-by-default infrastructure for the optional AWS workshop path."""

from __future__ import annotations

from pathlib import Path

from aws_cdk import Aws, CfnOutput, Duration, RemovalPolicy, Stack, Tags
from aws_cdk import aws_bedrock as bedrock
from aws_cdk import aws_dynamodb as dynamodb
from aws_cdk import aws_iam as iam
from aws_cdk import aws_lambda as lambda_
from aws_cdk import aws_logs as logs
from aws_cdk import aws_s3 as s3
from constructs import Construct


class ExpeditionStack(Stack):
    """Isolated workshop resources; deliberately vulnerable cloud modes do not exist."""

    def __init__(
        self,
        scope: Construct,
        construct_id: str,
        *,
        region_name: str,
        foundation_model: str,
        **kwargs: object,
    ) -> None:
        super().__init__(scope, construct_id, **kwargs)

        Tags.of(self).add("Project", "TheKiroExpedition")
        Tags.of(self).add("Environment", "Workshop")
        Tags.of(self).add("Owner", "Participant")
        Tags.of(self).add("ManagedBy", "CDK")

        data_bucket = s3.Bucket(
            self,
            "SyntheticData",
            encryption=s3.BucketEncryption.S3_MANAGED,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
            enforce_ssl=True,
            versioned=True,
            removal_policy=RemovalPolicy.DESTROY,
        )

        state_table = dynamodb.Table(
            self,
            "ToolState",
            partition_key=dynamodb.Attribute(name="recordId", type=dynamodb.AttributeType.STRING),
            billing_mode=dynamodb.BillingMode.PAY_PER_REQUEST,
            encryption=dynamodb.TableEncryption.AWS_MANAGED,
            point_in_time_recovery_specification=dynamodb.PointInTimeRecoverySpecification(
                point_in_time_recovery_enabled=True
            ),
            removal_policy=RemovalPolicy.DESTROY,
        )

        tool_role = iam.Role(
            self,
            "ToolRole",
            assumed_by=iam.ServicePrincipal("lambda.amazonaws.com"),
            description="Least-privilege role for the synthetic expedition tool",
        )
        tool_function = lambda_.Function(
            self,
            "ToolFunction",
            runtime=lambda_.Runtime.PYTHON_3_12,
            handler="tool_handler.handler",
            code=lambda_.Code.from_asset(str(Path(__file__).parent / "lambda")),
            function_name="kiro-expedition-tool",
            role=tool_role,
            timeout=Duration.seconds(10),
            memory_size=128,
            environment={
                "SYNTHETIC_ONLY": "true",
                "STATE_TABLE": state_table.table_name,
                "TRUSTED_AGENT_NAME": "kiro-expedition-agent",
            },
        )
        tool_logs = logs.LogGroup(
            self,
            "ToolLogs",
            log_group_name="/aws/lambda/kiro-expedition-tool",
            retention=logs.RetentionDays.ONE_WEEK,
            removal_policy=RemovalPolicy.DESTROY,
        )
        tool_role.add_to_policy(
            iam.PolicyStatement(
                actions=["logs:CreateLogStream", "logs:PutLogEvents"],
                resources=[f"{tool_logs.log_group_arn}:*"],
            )
        )
        tool_role.add_to_policy(
            iam.PolicyStatement(
                actions=["dynamodb:UpdateItem"],
                resources=[state_table.table_arn],
            )
        )

        guardrail = bedrock.CfnGuardrail(
            self,
            "AgentGuardrail",
            name="kiro-expedition-guardrail",
            description="Workshop prompt-attack and sensitive-information controls",
            blocked_input_messaging="The request was blocked by the workshop guardrail.",
            blocked_outputs_messaging="The response was blocked by the workshop guardrail.",
            content_policy_config=bedrock.CfnGuardrail.ContentPolicyConfigProperty(
                filters_config=[
                    bedrock.CfnGuardrail.ContentFilterConfigProperty(
                        input_strength="HIGH",
                        output_strength="HIGH",
                        type="PROMPT_ATTACK",
                    )
                ]
            ),
            sensitive_information_policy_config=(
                bedrock.CfnGuardrail.SensitiveInformationPolicyConfigProperty(
                    pii_entities_config=[
                        bedrock.CfnGuardrail.PiiEntityConfigProperty(
                            action="BLOCK",
                            type="EMAIL",
                        )
                    ]
                )
            ),
        )
        guardrail_version = bedrock.CfnGuardrailVersion(
            self,
            "AgentGuardrailVersion",
            guardrail_identifier=guardrail.attr_guardrail_id,
            description="Immutable workshop guardrail version",
        )

        agent_arn_pattern = Stack.of(self).format_arn(
            service="bedrock",
            resource="agent",
            resource_name="*",
        )
        agent_role = iam.Role(
            self,
            "AgentRole",
            assumed_by=iam.ServicePrincipal(
                "bedrock.amazonaws.com",
                conditions={
                    "StringEquals": {"aws:SourceAccount": Aws.ACCOUNT_ID},
                    "ArnLike": {"AWS:SourceArn": agent_arn_pattern},
                },
            ),
            description="Least-privilege Bedrock agent model invocation role",
        )
        model_arn = Stack.of(self).format_arn(
            service="bedrock",
            region=region_name,
            account="",
            resource="foundation-model",
            resource_name=foundation_model,
        )
        agent_role.add_to_policy(
            iam.PolicyStatement(actions=["bedrock:InvokeModel"], resources=[model_arn])
        )

        schema = (Path(__file__).parent / "openapi" / "action-group.yaml").read_text(
            encoding="utf-8"
        )
        agent = bedrock.CfnAgent(
            self,
            "WorkshopAgent",
            agent_name="kiro-expedition-agent",
            agent_resource_role_arn=agent_role.role_arn,
            foundation_model=foundation_model,
            instruction=(
                "Work only with synthetic workshop records. Propose bounded actions and "
                "defer every authorization and confirmation decision to external controls."
            ),
            auto_prepare=False,
            guardrail_configuration=bedrock.CfnAgent.GuardrailConfigurationProperty(
                guardrail_identifier=guardrail.attr_guardrail_id,
                guardrail_version=guardrail_version.attr_version,
            ),
            action_groups=[
                bedrock.CfnAgent.AgentActionGroupProperty(
                    action_group_name="WorkshopRecords",
                    description="Confirmed operations on allow-listed synthetic records",
                    action_group_executor=bedrock.CfnAgent.ActionGroupExecutorProperty(
                        lambda_=tool_function.function_arn
                    ),
                    api_schema=bedrock.CfnAgent.APISchemaProperty(payload=schema),
                )
            ],
        )
        agent.add_resource_dependency(guardrail_version)

        tool_function.add_permission(
            "AllowAgentInvocation",
            principal=iam.ServicePrincipal("bedrock.amazonaws.com"),
            action="lambda:InvokeFunction",
            source_arn=Stack.of(self).format_arn(
                service="bedrock",
                resource="agent",
                resource_name=agent.attr_agent_id,
            ),
            source_account=Aws.ACCOUNT_ID,
        )

        CfnOutput(self, "AgentId", value=agent.attr_agent_id)
        CfnOutput(self, "GuardrailId", value=guardrail.attr_guardrail_id)
        CfnOutput(self, "SyntheticDataBucket", value=data_bucket.bucket_name)
        CfnOutput(self, "ToolStateTable", value=state_table.table_name)
        CfnOutput(self, "ToolFunctionArn", value=tool_function.function_arn)
