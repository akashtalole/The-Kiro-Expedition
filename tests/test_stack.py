import json
import sys
from pathlib import Path

import aws_cdk as cdk
from aws_cdk.assertions import Match, Template

INFRA = Path(__file__).parents[1] / "infra"
sys.path.insert(0, str(INFRA))
from expedition_stack import ExpeditionStack  # noqa: E402


def _template() -> Template:
    app = cdk.App()
    stack = ExpeditionStack(
        app,
        "TestStack",
        region_name="us-east-1",
        foundation_model="amazon.nova-lite-v1:0",
    )
    return Template.from_stack(stack)


def test_storage_is_encrypted_private_and_recoverable() -> None:
    template = _template()
    template.has_resource_properties(
        "AWS::S3::Bucket",
        {
            "BucketEncryption": {
                "ServerSideEncryptionConfiguration": [
                    {"ServerSideEncryptionByDefault": {"SSEAlgorithm": "AES256"}}
                ]
            },
            "PublicAccessBlockConfiguration": {
                "BlockPublicAcls": True,
                "BlockPublicPolicy": True,
                "IgnorePublicAcls": True,
                "RestrictPublicBuckets": True,
            },
        },
    )
    template.has_resource_properties(
        "AWS::DynamoDB::Table",
        {
            "PointInTimeRecoverySpecification": {"PointInTimeRecoveryEnabled": True},
            "SSESpecification": {"SSEEnabled": True},
        },
    )


def test_logs_are_bounded_and_roles_are_least_privilege() -> None:
    template = _template()
    template.has_resource_properties("AWS::Logs::LogGroup", {"RetentionInDays": 7})
    document = template.to_json()
    policies = [
        resource["Properties"]["PolicyDocument"]
        for resource in document["Resources"].values()
        if resource["Type"] == "AWS::IAM::Policy"
    ]
    assert policies
    statements = [statement for policy in policies for statement in policy["Statement"]]
    assert all(statement["Action"] != "*" for statement in statements)
    assert all(statement["Resource"] != "*" for statement in statements)
    assert "AdministratorAccess" not in json.dumps(document)


def test_tool_invocation_is_bound_to_server_owned_agent_context() -> None:
    template = _template()
    template.has_resource_properties(
        "AWS::Lambda::Function",
        {
            "Environment": {
                "Variables": Match.object_like({"TRUSTED_AGENT_NAME": "kiro-expedition-agent"})
            }
        },
    )
    template.has_resource_properties(
        "AWS::Lambda::Permission",
        {
            "Action": "lambda:InvokeFunction",
            "Principal": "bedrock.amazonaws.com",
            "SourceAccount": {"Ref": "AWS::AccountId"},
            "SourceArn": Match.object_like({"Fn::Join": Match.any_value()}),
        },
    )


def test_agent_role_trust_is_scoped_to_account_agents() -> None:
    template = _template()
    template.has_resource_properties(
        "AWS::IAM::Role",
        {
            "AssumeRolePolicyDocument": {
                "Statement": Match.array_with(
                    [
                        Match.object_like(
                            {
                                "Principal": {"Service": "bedrock.amazonaws.com"},
                                "Condition": {
                                    "StringEquals": {
                                        "aws:SourceAccount": {"Ref": "AWS::AccountId"}
                                    },
                                    "ArnLike": {
                                        "AWS:SourceArn": {
                                            "Fn::Join": [
                                                "",
                                                [
                                                    "arn:",
                                                    {"Ref": "AWS::Partition"},
                                                    ":bedrock:",
                                                    {"Ref": "AWS::Region"},
                                                    ":",
                                                    {"Ref": "AWS::AccountId"},
                                                    ":agent/*",
                                                ],
                                            ]
                                        }
                                    },
                                },
                            }
                        )
                    ]
                )
            }
        },
    )


def test_agent_uses_guardrail_and_confirmed_action_schema() -> None:
    template = _template()
    template.has_resource_properties(
        "AWS::Bedrock::Guardrail",
        {
            "ContentPolicyConfig": {
                "FiltersConfig": [
                    {
                        "InputStrength": "HIGH",
                        "OutputStrength": "HIGH",
                        "Type": "PROMPT_ATTACK",
                    }
                ]
            },
            "SensitiveInformationPolicyConfig": Match.object_like(
                {"PiiEntitiesConfig": Match.any_value()}
            ),
        },
    )
    template.has_resource_properties(
        "AWS::Bedrock::Agent",
        {
            "FoundationModel": "amazon.nova-lite-v1:0",
            "GuardrailConfiguration": {
                "GuardrailIdentifier": Match.any_value(),
                "GuardrailVersion": Match.any_value(),
            },
            "ActionGroups": [
                Match.object_like(
                    {
                        "ActionGroupName": "WorkshopRecords",
                        "ApiSchema": {
                            "Payload": Match.string_like_regexp("x-requireConfirmation: ENABLED")
                        },
                    }
                )
            ],
        },
    )
