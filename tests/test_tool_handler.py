import importlib.util
from pathlib import Path


def _module():
    path = Path(__file__).parents[1] / "infra/lambda/tool_handler.py"
    spec = importlib.util.spec_from_file_location("tool_handler_example", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_handler_fails_closed_and_allows_synthetic_record(monkeypatch) -> None:
    module = _module()

    class FakeDynamoDB:
        def update_item(self, **request):
            assert request["TableName"] == "synthetic-state"
            assert request["Key"] == {"recordId": {"S": "SYN-001"}}

    monkeypatch.setattr(module.boto3, "client", lambda service: FakeDynamoDB())
    event = {
        "actionGroup": "WorkshopRecords",
        "apiPath": "/records/{recordId}",
        "httpMethod": "POST",
        "parameters": [{"name": "recordId", "value": "SYN-001"}],
        "agent": {"name": "kiro-expedition-agent"},
        "sessionAttributes": {"principal": "caller-controlled-value"},
    }
    monkeypatch.setenv("SYNTHETIC_ONLY", "true")
    monkeypatch.setenv("STATE_TABLE", "synthetic-state")
    monkeypatch.setenv("TRUSTED_AGENT_NAME", "kiro-expedition-agent")
    assert module.handler(event, None)["response"]["httpStatusCode"] == 200
    for field, value in (
        ("actionGroup", "OtherGroup"),
        ("apiPath", "/other"),
        ("httpMethod", "GET"),
    ):
        invalid_event = event | {field: value}
        response = module.handler(invalid_event, None)
        assert response["response"]["httpStatusCode"] == 403
        assert (
            "operation_not_allowed"
            in response["response"]["responseBody"]["application/json"]["body"]
        )
    event["parameters"][0]["value"] = "REAL-001"
    assert module.handler(event, None)["response"]["httpStatusCode"] == 403
    monkeypatch.delenv("SYNTHETIC_ONLY")
    event["parameters"][0]["value"] = "SYN-001"
    assert module.handler(event, None)["response"]["httpStatusCode"] == 503


def test_caller_session_attributes_cannot_establish_identity(monkeypatch) -> None:
    module = _module()
    monkeypatch.setenv("TRUSTED_AGENT_NAME", "kiro-expedition-agent")
    event = {
        "actionGroup": "WorkshopRecords",
        "apiPath": "/records/{recordId}",
        "httpMethod": "POST",
        "parameters": [{"name": "recordId", "value": "SYN-001"}],
        "sessionAttributes": {"principal": "workshop-user"},
    }

    response = module.handler(event, None)

    assert response["response"]["httpStatusCode"] == 403
    assert (
        "application_context_not_allowed"
        in response["response"]["responseBody"]["application/json"]["body"]
    )
