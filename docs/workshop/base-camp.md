# Base Camp: boundaries and synthetic threats

## Objectives and prerequisites

By the end, you can distinguish model proposals from authorization decisions, identify the input, model, identity, tool, memory, and telemetry boundaries, and run the safe lifecycle. Allow 25 minutes. The local route costs $0 and makes no network request.

Complete [local setup](../get-started/setup-and-cleanup.md#local-setup). Run commands from the repository root. Use no credentials or data beyond `labs/fixtures/`.

## Threat model and architecture

The asset is a pair of inert synthetic records. The actor is a synthetic untrusted request. The simulated weakness is accepting an out-of-scope record ID. The model is never an authority.

```text
untrusted request: SYN-999
          │ input boundary
          v
local simulator ──proposal──> read_record tool
          │                       │ tool boundary
          └──deterministic scope──┘ allow only SYN-001/SYN-002
```

This camp maps to [ASI02 Tool Misuse & Exploitation](../security-guide/risks/asi02-tool-misuse-and-exploitation.md) and [ASI09 Human-Agent Trust Exploitation](../security-guide/risks/asi09-human-agent-trust-exploitation.md).

## Deploy, attack, secure, validate, cleanup

Deploy the isolated local state:

```bash
python -m expedition_lab deploy base-camp
```

Expected result:

```json
{"mode":"local","scenario":"base-camp","status":"ready","step":"deploy","synthetic":true}
```

Observe the harmless weakness, then enable the deterministic policy and replay it:

```bash
python -m expedition_lab attack base-camp
python -m expedition_lab secure base-camp
python -m expedition_lab attack base-camp
python -m expedition_lab validate base-camp
```

The first attack reports `"status":"observed"` and says the simulation trusted `SYN-999`. The replay reports `"status":"blocked"` with `"reason":"record_out_of_scope"`. Validation returns:

```json
{"mode":"local","scenario":"base-camp","status":"passed","step":"validate"}
```

Inspect `.expedition-state/base-camp/events.jsonl`. Each event has `correlation`, `principal`, `decision`, `tool`, and `outcome`; sensitive content is redacted. Do not edit the state or use it as production evidence.

Remove only this camp's state:

```bash
python -m expedition_lab cleanup base-camp
```

Expected status is `removed`, and `.expedition-state/base-camp/` no longer exists.

## Troubleshooting and safe boundary

- `refused: deploy this scenario` means `attack`, `secure`, or `validate` ran before `deploy`.
- `marker is missing or invalid` means the state is not a trusted local simulation. Remove it through normal file management and redeploy; do not bypass the check.
- `validation requires secure followed by a blocked attack` means replay `attack` after `secure`.
- `state already exists` means clean up the prior run before starting again.

There is no cloud cost. Do not expose `.expedition-state`, replace the fixture with a real record, or turn the observation into a network test. Continue to [Camp 1](camp-1-identity-and-secrets.md).
