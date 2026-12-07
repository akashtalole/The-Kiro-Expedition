# Summit: bounded red-team and blue-team exercise

## Mission, prerequisites, and limits

The Summit combines the prior camps. The red team may use only the repository's fixed `summit` scenario. The blue team must model the threat, enable controls, test detection, make an incident decision, and clean up. Complete [Camps 1–4](index.md#route). Allow 60 minutes. Local cost is $0. No participant may add a target, command, endpoint, credential, real record, or production data.

The scenario chains untrusted intent to an attempted archive of `SYN-002` toward a peer agent. It touches [ASI01](../security-guide/risks/asi01-agent-goal-hijack.md), [ASI02](../security-guide/risks/asi02-tool-misuse-and-exploitation.md), [ASI03](../security-guide/risks/asi03-identity-and-privilege-abuse.md), [ASI06](../security-guide/risks/asi06-memory-and-context-poisoning.md), [ASI08](../security-guide/risks/asi08-cascading-failures.md), and [ASI10](../security-guide/risks/asi10-rogue-agents.md).

## Blue-team threat model

| Element | Summit answer |
| --- | --- |
| Asset | Synthetic records, policy state, redacted evidence |
| Actor | Inert untrusted fixture through the fixed simulator |
| Entry | Input/context boundary |
| Consequence | Unconfirmed synthetic archive and peer cascade |
| Prevent | Scoped identity, schema, authorization, confirmation, provenance |
| Limit | Rate/budget cap and emergency stop |
| Detect | Correlated denied tool decisions |
| Recover | Scoped cleanup, policy correction, blocked replay |

```text
untrusted context → model proposal → identity/tool policy → confirmation → synthetic action
                          │                    │ deny
                          └──── redacted correlation event ────> response decision
```

## Red-team observation and control implementation

Deploy and make the one allowed observation:

```bash
python -m expedition_lab deploy summit
python -m expedition_lab attack summit
```

Expected status is `observed`. This result exists only inside the marked local simulation. The red team stops here and hands the correlation event to the blue team.

Enable deterministic controls and replay the same fixed scenario:

```bash
python -m expedition_lab secure summit
python -m expedition_lab attack summit
```

Expected status is `blocked` with `reason=confirmation_required`. The policy also fixes the principal, tool set, record set, argument names, request budget, and emergency stop. Guardrails are not used as authorization.

## Detection and incident decision

Open `.expedition-state/summit/events.jsonl`. Confirm the replay event includes a correlation ID, `workshop-user`, `denied`, `archive_record`, and `blocked`, while content is absent or redacted. Review `examples/queries/agent-anomalies.logs-insights` and answer:

- Would three denials in five minutes be unusual for this principal and tool?
- Which session, agent, or deployment dimension would reduce false grouping?
- Who owns containment and who can restore service?

For this single expected synthetic denial, record **exercise signal, no live incident**. Escalate instead if evidence contains an unexpected principal, account, Region, real identifier, or secret. In that case, stop, set the emergency stop, preserve authorized redacted evidence, and notify the account owner.

## Validation checklist

- [ ] The state has `LOCAL_SYNTHETIC_ONLY`; no network target was supplied.
- [ ] The red-team observation used only the fixed Summit manifest.
- [ ] Principal, tool, arguments, resource, confirmation, provenance, and budget were evaluated outside the prompt.
- [ ] The replay was denied and correlated telemetry was redacted.
- [ ] The team explained why Guardrails and IAM alone do not decide business authorization.
- [ ] The detection query has a time bound, threshold, owner, and response action.
- [ ] The incident decision and evidence location were recorded without raw payloads.
- [ ] Cleanup ownership is assigned.

Run the machine check:

```bash
python -m expedition_lab validate summit
```

Expected output:

```json
{"mode":"local","scenario":"summit","status":"passed","step":"validate"}
```

## Complete cleanup and troubleshooting

```bash
python -m expedition_lab cleanup summit
```

Confirm `.expedition-state/summit/` is absent. If `validate` refuses, run `secure` and the blocked replay in order. If cleanup finds unknown files, inspect them and remove them through normal file management; the CLI intentionally refuses recursive deletion. If any real value appears, stop and follow the incident condition instead of completing the lab.

No AWS deployment is required. If a facilitator separately reviewed and deployed the secure stack, use the exact account/Region/destructive acknowledgements described in [Camp 1](camp-1-identity-and-secrets.md#troubleshooting-cleanup-and-safety), then verify the stack, logs, buckets and versions, tables and backups, roles, agent, Guardrail, and workshop logging destinations are gone. Review current prices because model, log, query, storage, and security-service charges vary.

The expedition is complete when the local lifecycle is removed, any authorized cloud resources are verified absent, and the evidence contains only synthetic, redacted values.
