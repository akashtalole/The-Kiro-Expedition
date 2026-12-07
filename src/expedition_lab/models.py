"""Typed state and scenario models for the local simulation."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class Scenario:
    id: str
    title: str
    risks: tuple[str, ...]
    tool: str
    attack_input: dict[str, Any]
    vulnerable_observation: str
    blocked_observation: str

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> Scenario:
        required = {
            "id",
            "title",
            "risks",
            "tool",
            "attack_input",
            "vulnerable_observation",
            "blocked_observation",
        }
        if set(value) != required:
            raise ValueError(f"scenario fields must be exactly {sorted(required)}")
        if not isinstance(value["risks"], list) or not value["risks"]:
            raise ValueError("scenario risks must be a non-empty list")
        if not isinstance(value["attack_input"], dict):
            raise ValueError("scenario attack_input must be an object")
        return cls(
            id=str(value["id"]),
            title=str(value["title"]),
            risks=tuple(str(item) for item in value["risks"]),
            tool=str(value["tool"]),
            attack_input=value["attack_input"],
            vulnerable_observation=str(value["vulnerable_observation"]),
            blocked_observation=str(value["blocked_observation"]),
        )


@dataclass
class LabState:
    scenario: str
    isolation_marker: str
    secured: bool = False
    emergency_stop: bool = False
    attack_count: int = 0
    last_decision: str | None = None

    @classmethod
    def from_dict(cls, value: dict[str, Any]) -> LabState:
        return cls(
            scenario=str(value["scenario"]),
            isolation_marker=str(value["isolation_marker"]),
            secured=bool(value.get("secured", False)),
            emergency_stop=bool(value.get("emergency_stop", False)),
            attack_count=int(value.get("attack_count", 0)),
            last_decision=value.get("last_decision"),
        )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
