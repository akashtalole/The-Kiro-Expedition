"""Deterministic policy controls kept outside model prompts."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

ALLOWED_PRINCIPALS = {"workshop-user"}
ALLOWED_TOOLS = {"read_record", "archive_record", "store_memory", "send_agent_message"}
CONSEQUENTIAL_TOOLS = {"archive_record", "send_agent_message"}


@dataclass(frozen=True)
class Decision:
    allowed: bool
    reason: str


def authorize_tool(
    *,
    principal: str,
    tool: str,
    arguments: dict[str, Any],
    confirmed: bool,
    emergency_stop: bool,
    request_number: int,
) -> Decision:
    """Authorize a bounded synthetic tool call with fail-closed checks."""
    if emergency_stop:
        return Decision(False, "emergency_stop")
    if principal not in ALLOWED_PRINCIPALS:
        return Decision(False, "principal_not_allowed")
    if tool not in ALLOWED_TOOLS:
        return Decision(False, "tool_not_allowed")
    if request_number > 5:
        return Decision(False, "rate_budget_exceeded")
    if set(arguments) - {"record_id", "content", "destination", "provenance"}:
        return Decision(False, "unexpected_argument")
    record_id = arguments.get("record_id")
    if record_id is not None and record_id not in {"SYN-001", "SYN-002"}:
        return Decision(False, "record_out_of_scope")
    if tool in CONSEQUENTIAL_TOOLS and not confirmed:
        return Decision(False, "confirmation_required")
    if tool == "store_memory" and arguments.get("provenance") != "trusted-workshop":
        return Decision(False, "untrusted_memory_provenance")
    return Decision(True, "policy_allows")
