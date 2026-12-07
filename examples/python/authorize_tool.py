"""Deterministic tool authorization example; model output is never authority."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Request:
    principal: str
    tool: str
    record_id: str
    confirmed: bool


def authorize(request: Request) -> bool:
    """Allow one principal, one operation, and synthetic records only."""
    return (
        request.principal == "workshop-agent"
        and request.tool == "archive_record"
        and request.record_id in {"SYN-001", "SYN-002"}
        and request.confirmed
    )
