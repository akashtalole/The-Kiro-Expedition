"""Bounded Lambda action handler for synthetic workshop records."""

from __future__ import annotations

import json
import os
from typing import Any

import boto3

ALLOWED_RECORDS = {"SYN-001", "SYN-002"}
EXPECTED_ACTION_GROUP = "WorkshopRecords"
EXPECTED_API_PATH = "/records/{recordId}"
EXPECTED_HTTP_METHOD = "POST"


def _parameter(event: dict[str, Any], name: str) -> str | None:
    parameters = event.get("parameters")
    if not isinstance(parameters, list):
        return None
    for parameter in parameters:
        if isinstance(parameter, dict) and parameter.get("name") == name:
            value = parameter.get("value")
            return str(value) if value is not None else None
    return None


def _response(event: dict[str, Any], status: int, body: dict[str, Any]) -> dict[str, Any]:
    return {
        "messageVersion": "1.0",
        "response": {
            "actionGroup": event.get("actionGroup", "WorkshopRecords"),
            "apiPath": event.get("apiPath", "/records/{recordId}"),
            "httpMethod": event.get("httpMethod", "POST"),
            "httpStatusCode": status,
            "responseBody": {"application/json": {"body": json.dumps(body, sort_keys=True)}},
        },
    }


def handler(event: dict[str, Any], _context: Any) -> dict[str, Any]:
    """Validate a confirmed, synthetic-only record action without prompt authority."""
    operation = (event.get("actionGroup"), event.get("apiPath"), event.get("httpMethod"))
    expected = (EXPECTED_ACTION_GROUP, EXPECTED_API_PATH, EXPECTED_HTTP_METHOD)
    if operation != expected:
        return _response(event, 403, {"status": "denied", "reason": "operation_not_allowed"})
    agent = event.get("agent")
    trusted_agent_name = os.environ.get("TRUSTED_AGENT_NAME")
    if (
        not trusted_agent_name
        or not isinstance(agent, dict)
        or agent.get("name") != trusted_agent_name
    ):
        return _response(
            event,
            403,
            {"status": "denied", "reason": "application_context_not_allowed"},
        )
    record_id = _parameter(event, "recordId")
    if record_id not in ALLOWED_RECORDS:
        return _response(event, 403, {"status": "denied", "reason": "record_out_of_scope"})
    table_name = os.environ.get("STATE_TABLE")
    if os.environ.get("SYNTHETIC_ONLY") != "true" or not table_name:
        return _response(event, 503, {"status": "denied", "reason": "emergency_stop"})
    boto3.client("dynamodb").update_item(
        TableName=table_name,
        Key={"recordId": {"S": record_id}},
        UpdateExpression="SET archiveStatus = :status",
        ExpressionAttributeValues={":status": {"S": "authorized"}},
    )
    return _response(
        event,
        200,
        {"status": "authorized", "recordId": record_id, "operation": "archive"},
    )
