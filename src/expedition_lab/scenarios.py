"""Scenario loading with a fixed repository-owned manifest set."""

from __future__ import annotations

import json
from pathlib import Path

from expedition_lab.models import Scenario

SCENARIO_IDS = ("base-camp", "camp1", "camp2", "camp3", "camp4", "summit")
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
SCENARIOS_DIR = REPOSITORY_ROOT / "labs" / "scenarios"


def load_scenario(scenario_id: str, scenarios_dir: Path = SCENARIOS_DIR) -> Scenario:
    if scenario_id not in SCENARIO_IDS:
        raise ValueError(f"unknown scenario: {scenario_id}")
    path = scenarios_dir / f"{scenario_id}.json"
    value = json.loads(path.read_text(encoding="utf-8"))
    scenario = Scenario.from_dict(value)
    if scenario.id != scenario_id:
        raise ValueError(f"scenario id mismatch in {path}")
    return scenario
