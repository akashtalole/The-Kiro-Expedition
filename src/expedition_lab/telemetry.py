"""Structured, redacted telemetry for local exercises."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

SENSITIVE_KEYS = {"authorization", "password", "secret", "token", "content"}
SECRET_PATTERN = re.compile(r"(?i)(bearer\s+\S+|AKIA[0-9A-Z]{16})")


def redact(value: Any, key: str = "") -> Any:
    if key.lower() in SENSITIVE_KEYS:
        return "[REDACTED]"
    if isinstance(value, dict):
        return {item_key: redact(item, item_key) for item_key, item in value.items()}
    if isinstance(value, list):
        return [redact(item) for item in value]
    if isinstance(value, str):
        return SECRET_PATTERN.sub("[REDACTED]", value)
    return value


def emit(
    events_path: Path,
    *,
    correlation: str,
    principal: str,
    decision: str,
    tool: str,
    outcome: str,
    details: dict[str, Any] | None = None,
) -> dict[str, Any]:
    event = redact(
        {
            "correlation": correlation,
            "principal": principal,
            "decision": decision,
            "tool": tool,
            "outcome": outcome,
            "details": details or {},
        }
    )
    events_path.parent.mkdir(parents=True, exist_ok=True)
    with events_path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(event, sort_keys=True) + "\n")
    return event
