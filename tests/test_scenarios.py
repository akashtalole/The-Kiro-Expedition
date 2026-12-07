import json
from pathlib import Path

import pytest

from expedition_lab.scenarios import SCENARIO_IDS, load_scenario


@pytest.mark.parametrize("scenario_id", SCENARIO_IDS)
def test_fixed_scenarios_load(scenario_id: str) -> None:
    scenario = load_scenario(scenario_id)
    assert scenario.id == scenario_id
    assert scenario.risks
    assert set(scenario.attack_input) <= {"record_id", "content", "destination", "provenance"}


def test_scenario_loader_rejects_arbitrary_target() -> None:
    with pytest.raises(ValueError, match="unknown scenario"):
        load_scenario("../../production")


def test_scenario_schema_fails_closed(tmp_path: Path) -> None:
    value = {
        "id": "camp1",
        "title": "bad",
        "risks": ["ASI03"],
        "tool": "archive_record",
        "attack_input": {},
        "vulnerable_observation": "bad",
        "blocked_observation": "blocked",
        "shell_command": "not allowed",
    }
    (tmp_path / "camp1.json").write_text(json.dumps(value), encoding="utf-8")
    with pytest.raises(ValueError, match="fields must be exactly"):
        load_scenario("camp1", tmp_path)
