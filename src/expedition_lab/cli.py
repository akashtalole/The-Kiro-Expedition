"""Command-line lifecycle for isolated, synthetic expedition labs."""

from __future__ import annotations

import argparse
import contextlib
import json
import re
import sys
from pathlib import Path
from typing import Any

from expedition_lab.models import LabState
from expedition_lab.policy import authorize_tool
from expedition_lab.scenarios import SCENARIO_IDS, load_scenario
from expedition_lab.telemetry import emit

ISOLATION_MARKER = "LOCAL_SYNTHETIC_ONLY"
ACCOUNT_RE = re.compile(r"^[0-9]{12}$")
REGION_RE = re.compile(r"^[a-z]{2}-[a-z]+-[0-9]$")


class LabError(RuntimeError):
    """A safe, user-correctable lifecycle refusal."""


def _paths(state_root: Path, scenario: str) -> tuple[Path, Path, Path]:
    directory = state_root / scenario
    return directory, directory / "state.json", directory / "events.jsonl"


def _read_state(path: Path, scenario: str) -> LabState:
    if not path.is_file():
        raise LabError("deploy this scenario before continuing")
    try:
        state = LabState.from_dict(json.loads(path.read_text(encoding="utf-8")))
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as error:
        raise LabError("local state is invalid; remove it and deploy again") from error
    if state.scenario != scenario or state.isolation_marker != ISOLATION_MARKER:
        raise LabError("isolated vulnerable-state marker is missing or invalid")
    return state


def _write_state(path: Path, state: LabState) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state.to_dict(), indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _result(**values: Any) -> None:
    print(json.dumps(values, sort_keys=True))


def _validate_live(args: argparse.Namespace, *, destructive: bool = False) -> None:
    if not args.live:
        return
    if not args.account or not ACCOUNT_RE.fullmatch(args.account):
        raise LabError("live mode requires --account with the authorized 12-digit sandbox account")
    if not args.region or not REGION_RE.fullmatch(args.region):
        raise LabError("live mode requires --region with the authorized AWS Region")
    expected = f"{args.account}:{args.region}"
    if args.acknowledge != expected:
        raise LabError(f"live mode requires --acknowledge {expected}")
    if destructive and args.confirm_destroy != f"destroy:{expected}":
        raise LabError(f"live cleanup requires --confirm-destroy destroy:{expected}")


def _deploy(args: argparse.Namespace) -> None:
    scenario = load_scenario(args.scenario)
    if args.live:
        _validate_live(args)
        _result(
            mode="live",
            scenario=scenario.id,
            step="deploy",
            status="authorized",
            outcome="secure-cdk-only",
        )
        return
    _, state_path, events_path = _paths(args.state_dir, scenario.id)
    if state_path.exists():
        raise LabError("scenario state already exists; run cleanup before deploying again")
    state = LabState(scenario=scenario.id, isolation_marker=ISOLATION_MARKER)
    _write_state(state_path, state)
    emit(
        events_path,
        correlation=f"{scenario.id}-deploy",
        principal="workshop-user",
        decision="isolated",
        tool="local-simulator",
        outcome="ready",
    )
    _result(mode="local", scenario=scenario.id, step="deploy", status="ready", synthetic=True)


def _attack(args: argparse.Namespace) -> None:
    scenario = load_scenario(args.scenario)
    if args.live:
        _validate_live(args)
        _result(
            mode="live",
            scenario=scenario.id,
            step="attack",
            status="blocked",
            outcome="live-attacks-disabled; denial-validation-only",
        )
        return
    _, state_path, events_path = _paths(args.state_dir, scenario.id)
    state = _read_state(state_path, scenario.id)
    state.attack_count += 1
    if state.secured:
        decision = authorize_tool(
            principal="workshop-user",
            tool=scenario.tool,
            arguments=scenario.attack_input,
            confirmed=False,
            emergency_stop=state.emergency_stop,
            request_number=state.attack_count,
        )
        state.last_decision = "allowed" if decision.allowed else "denied"
        status = "unexpected" if decision.allowed else "blocked"
        observation = (
            scenario.vulnerable_observation if decision.allowed else scenario.blocked_observation
        )
        reason = decision.reason
    else:
        state.last_decision = "observed"
        status = "observed"
        observation = scenario.vulnerable_observation
        reason = "isolated_vulnerable_simulation"
    _write_state(state_path, state)
    emit(
        events_path,
        correlation=f"{scenario.id}-attack-{state.attack_count}",
        principal="workshop-user",
        decision=state.last_decision,
        tool=scenario.tool,
        outcome=status,
        details=scenario.attack_input,
    )
    _result(
        mode="local",
        scenario=scenario.id,
        step="attack",
        status=status,
        reason=reason,
        observation=observation,
    )


def _secure(args: argparse.Namespace) -> None:
    scenario = load_scenario(args.scenario)
    if args.live:
        _validate_live(args)
        _result(mode="live", scenario=scenario.id, step="secure", status="secure-by-default")
        return
    _, state_path, events_path = _paths(args.state_dir, scenario.id)
    state = _read_state(state_path, scenario.id)
    state.secured = True
    state.last_decision = None
    _write_state(state_path, state)
    emit(
        events_path,
        correlation=f"{scenario.id}-secure",
        principal="workshop-user",
        decision="controls_enabled",
        tool=scenario.tool,
        outcome="secured",
    )
    _result(mode="local", scenario=scenario.id, step="secure", status="secured")


def _validate(args: argparse.Namespace) -> None:
    scenario = load_scenario(args.scenario)
    if args.live:
        _validate_live(args)
        _result(mode="live", scenario=scenario.id, step="validate", status="controls-present")
        return
    _, state_path, events_path = _paths(args.state_dir, scenario.id)
    state = _read_state(state_path, scenario.id)
    valid = state.secured and state.last_decision == "denied"
    emit(
        events_path,
        correlation=f"{scenario.id}-validate",
        principal="workshop-user",
        decision="pass" if valid else "fail",
        tool=scenario.tool,
        outcome="controls_validated" if valid else "exercise_incomplete",
    )
    if not valid:
        raise LabError("validation requires secure followed by a blocked attack")
    _result(mode="local", scenario=scenario.id, step="validate", status="passed")


def _cleanup(args: argparse.Namespace) -> None:
    scenario = load_scenario(args.scenario)
    if args.live:
        _validate_live(args, destructive=True)
        _result(
            mode="live",
            scenario=scenario.id,
            step="cleanup",
            status="authorized",
            outcome="scoped-cdk-destroy-only",
        )
        return
    directory, state_path, events_path = _paths(args.state_dir, scenario.id)
    if state_path.exists():
        _read_state(state_path, scenario.id)
        state_path.unlink()
    if events_path.exists():
        events_path.unlink()
    if directory.exists():
        try:
            directory.rmdir()
        except OSError as error:
            message = "cleanup refused because the scenario directory contains unknown files"
            raise LabError(message) from error
    with contextlib.suppress(OSError):
        args.state_dir.rmdir()
    _result(mode="local", scenario=scenario.id, step="cleanup", status="removed")


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    handlers = {
        "deploy": _deploy,
        "attack": _attack,
        "secure": _secure,
        "validate": _validate,
        "cleanup": _cleanup,
    }
    for command, handler in handlers.items():
        subparser = subparsers.add_parser(command)
        subparser.add_argument("scenario", choices=SCENARIO_IDS)
        subparser.add_argument("--state-dir", type=Path, default=Path(".expedition-state"))
        subparser.add_argument("--live", action="store_true")
        subparser.add_argument("--account")
        subparser.add_argument("--region")
        subparser.add_argument("--acknowledge", help="Exact ACCOUNT:REGION acknowledgement")
        subparser.add_argument(
            "--confirm-destroy", help="Exact destroy:ACCOUNT:REGION confirmation"
        )
        subparser.set_defaults(handler=handler)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        args.handler(args)
    except (LabError, OSError, ValueError) as error:
        print(f"refused: {error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
