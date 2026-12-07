"""Bounded Lambda action handler for synthetic workshop records."""

from __future__ import annotations

import json
import os
from typing import Any

import boto3

ALLOWED_RECORDS = {"SYN-001", "SYN-002"}


def _parameter(event: dict[str, Any], name: str) -> str | None:
    for parameter in event.get("parameters", []):
        if parameter.get("name") == name:
            return str(parameter.get("value", ""))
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
    record_id = _parameter(event, "recordId")
    session_attributes = event.get("sessionAttributes", {})
    if session_attributes.get("principal") != "workshop-user":
        return _response(event, 403, {"status": "denied", "reason": "principal_not_allowed"})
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
