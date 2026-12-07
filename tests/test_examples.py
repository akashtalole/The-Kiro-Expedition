import importlib.util
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[1]


def test_iam_example_is_scoped() -> None:
    policy = json.loads((ROOT / "examples/iam/agent-tool-policy.json").read_text(encoding="utf-8"))
    assert policy["Version"] == "2012-10-17"
    for statement in policy["Statement"]:
        assert statement["Effect"] == "Allow"
        assert statement["Action"] != "*"
        assert statement["Resource"] != "*"
        assert statement["Resource"].startswith("arn:aws:")


def test_action_schema_requires_confirmation_and_bounded_id() -> None:
    schema = yaml.safe_load((ROOT / "infra/openapi/action-group.yaml").read_text(encoding="utf-8"))
    operation = schema["paths"]["/records/{recordId}"]["post"]
    assert operation["x-requireConfirmation"] == "ENABLED"
    parameter = operation["parameters"][0]
    assert parameter["schema"]["enum"] == ["SYN-001", "SYN-002"]


def test_deterministic_python_authorizer() -> None:
    path = ROOT / "examples/python/authorize_tool.py"
    spec = importlib.util.spec_from_file_location("authorize_tool_example", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    request = module.Request("workshop-agent", "archive_record", "SYN-001", True)
    assert module.authorize(request)
    assert not module.authorize(module.Request("workshop-agent", "archive_record", "REAL", True))
    unconfirmed = module.Request("workshop-agent", "archive_record", "SYN-001", False)
    assert not module.authorize(unconfirmed)


def test_cedar_and_queries_keep_required_boundaries() -> None:
    cedar = (ROOT / "examples/agentcore/tool-policy.cedar").read_text(encoding="utf-8")
    assert 'principal == Agent::"workshop-agent"' in cedar
    assert "context.confirmed == true" in cedar
    assert "context.session_isolated == true" in cedar

    logs_query = (ROOT / "examples/queries/agent-anomalies.logs-insights").read_text(
        encoding="utf-8"
    )
    assert "correlation" in logs_query
    assert "deniedActions >= 3" in logs_query

    cloudtrail_query = (ROOT / "examples/queries/tool-events-cloudtrail-lake.sql").read_text(
        encoding="utf-8"
    )
    assert "eventSource" in cloudtrail_query
    assert "LIMIT 100" in cloudtrail_query
