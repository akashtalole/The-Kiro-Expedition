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
