import pytest

from expedition_lab.policy import authorize_tool


@pytest.mark.parametrize(
    ("changes", "reason"),
    [
        ({"principal": "unknown"}, "principal_not_allowed"),
        ({"tool": "shell"}, "tool_not_allowed"),
        ({"arguments": {"command": "anything"}}, "unexpected_argument"),
        ({"arguments": {"record_id": "REAL-001"}}, "record_out_of_scope"),
        ({"confirmed": False}, "confirmation_required"),
        ({"emergency_stop": True}, "emergency_stop"),
        ({"request_number": 6}, "rate_budget_exceeded"),
    ],
)
def test_policy_fails_closed(changes: dict[str, object], reason: str) -> None:
    values = {
        "principal": "workshop-user",
        "tool": "archive_record",
        "arguments": {"record_id": "SYN-001"},
        "confirmed": True,
        "emergency_stop": False,
        "request_number": 1,
    }
    values.update(changes)
    decision = authorize_tool(**values)  # type: ignore[arg-type]
    assert not decision.allowed
    assert decision.reason == reason


def test_policy_allows_bounded_confirmed_action() -> None:
    decision = authorize_tool(
        principal="workshop-user",
        tool="archive_record",
        arguments={"record_id": "SYN-001", "destination": "synthetic-archive"},
        confirmed=True,
        emergency_stop=False,
        request_number=1,
    )
    assert decision.allowed
