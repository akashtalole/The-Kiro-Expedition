import json
from pathlib import Path

import pytest

from expedition_lab.cli import ISOLATION_MARKER, main
from expedition_lab.scenarios import SCENARIO_IDS


def _run(state_dir: Path, command: str, scenario: str, *extra: str) -> int:
    return main([command, scenario, "--state-dir", str(state_dir), *extra])


@pytest.mark.parametrize("scenario", SCENARIO_IDS)
def test_complete_local_lifecycle_is_synthetic_and_scoped(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], scenario: str
) -> None:
    state_dir = tmp_path / "state"

    assert _run(state_dir, "deploy", scenario) == 0
    assert _run(state_dir, "attack", scenario) == 0
    first_attack = json.loads(capsys.readouterr().out.splitlines()[-1])
    assert first_attack["status"] == "observed"

    assert _run(state_dir, "secure", scenario) == 0
    assert _run(state_dir, "attack", scenario) == 0
    second_attack = json.loads(capsys.readouterr().out.splitlines()[-1])
    assert second_attack["status"] == "blocked"
    assert _run(state_dir, "validate", scenario) == 0

    events = (state_dir / scenario / "events.jsonl").read_text(encoding="utf-8")
    assert "Bearer synthetic-example-value" not in events
    for field in ("correlation", "principal", "decision", "tool", "outcome"):
        assert f'"{field}"' in events

    assert _run(state_dir, "cleanup", scenario) == 0
    assert not (state_dir / scenario).exists()


def test_attack_requires_valid_isolation_marker(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    state_dir = tmp_path / "state"
    assert _run(state_dir, "attack", "camp1") == 2
    assert "deploy this scenario" in capsys.readouterr().err

    scenario_dir = state_dir / "camp1"
    scenario_dir.mkdir(parents=True)
    (scenario_dir / "state.json").write_text(
        json.dumps({"scenario": "camp1", "isolation_marker": "wrong"}), encoding="utf-8"
    )
    assert _run(state_dir, "attack", "camp1") == 2
    assert "marker" in capsys.readouterr().err


def test_deploy_writes_only_local_marker(tmp_path: Path) -> None:
    state_dir = tmp_path / "state"
    assert _run(state_dir, "deploy", "base-camp") == 0
    state = json.loads((state_dir / "base-camp" / "state.json").read_text(encoding="utf-8"))
    assert state["isolation_marker"] == ISOLATION_MARKER
    assert state["secured"] is False


def test_live_mode_requires_exact_scope_and_destroy_confirmation(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    state_dir = tmp_path / "state"
    common = (
        "--live",
        "--account",
        "123456789012",
        "--region",
        "us-east-1",
        "--acknowledge",
        "123456789012:us-east-1",
    )
    assert _run(state_dir, "deploy", "camp1", "--live") == 2
    assert "--account" in capsys.readouterr().err
    assert _run(state_dir, "deploy", "camp1", *common) == 0
    assert not state_dir.exists()
    assert _run(state_dir, "attack", "camp1", *common) == 0
    assert "live-attacks-disabled" in capsys.readouterr().out
    assert _run(state_dir, "cleanup", "camp1", *common) == 2
    assert "--confirm-destroy" in capsys.readouterr().err
    assert (
        _run(
            state_dir,
            "cleanup",
            "camp1",
            *common,
            "--confirm-destroy",
            "destroy:123456789012:us-east-1",
        )
        == 0
    )
