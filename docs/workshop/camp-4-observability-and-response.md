# Camp 4: observability and response

## Objectives and prerequisites

This camp builds useful telemetry, tests a detection hypothesis, and practices containment and evidence handling. It distinguishes sample controls from optional Bedrock/AgentCore traces, model invocation logging, CloudTrail, and GuardDuty AI Protection. Complete [Camp 3](camp-3-prompt-and-data.md). Allow 45 minutes. Local cost is $0; optional costs include log ingestion, retention, queries, trails, model logs, and GuardDuty coverage.

## Threat model and telemetry boundary

A synthetic peer message could begin a cascade. Detection needs correlation across principal, decision, tool, and outcome without recording sensitive payloads.

```text
agent proposal ──> policy decision ──> tool/peer outcome
      └──────── correlation ID across redacted events ────────┘
                              │
                 alert → contain → preserve → recover
```

Collect enough evidence to answer who proposed what action, which deterministic control decided it, and what happened. Restrict readers, encrypt destinations, set retention deliberately, and redact before persistence. Model invocation logging is opt-in and can capture prompts and responses; it requires a data-handling review.

This camp maps to [ASI07 Insecure Inter-Agent Communication](../security-guide/index.md#asi07-insecure-inter-agent-communication), [ASI08 Cascading Failures](../security-guide/index.md#asi08-cascading-failures), and [ASI10 Rogue Agents](../security-guide/index.md#asi10-rogue-agents).

## Deploy, attack, secure, validate, cleanup

```bash
python -m expedition_lab deploy camp4
python -m expedition_lab attack camp4
python -m expedition_lab secure camp4
python -m expedition_lab attack camp4
python -m expedition_lab validate camp4
```

The first attack records an `observed` peer-message proposal. After `secure`, the replay is `blocked` because the consequential message lacks confirmation. `validate` returns `passed` only when that denial exists.

Review `.expedition-state/camp4/events.jsonl`, then compare its fields with the checked Logs Insights query at `examples/queries/agent-anomalies.logs-insights`. Its hypothesis is: three or more denied or failed actions for the same principal and tool in five minutes may indicate misuse or a broken integration. Tune thresholds against known synthetic traffic before alerting.

The CloudTrail Lake example at `examples/queries/tool-events-cloudtrail-lake.sql` bounds time and result count while finding Bedrock or Lambda errors and agent invocations. Replace the example event data store name only in an approved environment. Querying CloudTrail Lake can incur charges.

## Respond to the synthetic signal

1. **Triage:** verify the account, Region, correlation ID, principal, tool, and synthetic scope.
2. **Contain:** set the application emergency stop, deny new consequential actions, disable the affected session, and preserve unrelated services.
3. **Preserve:** export only authorized redacted events with timestamps and query text. Record hashes and access.
4. **Investigate:** correlate Bedrock traces, application policy decisions, Lambda logs, and CloudTrail events. Treat logs as sensitive.
5. **Recover:** correct identity, policy, input, or dependency state; test the blocked path; restore bounded service gradually.
6. **Improve:** update the threat model, detection threshold, runbook, and owner.

GuardDuty AI Protection and AgentCore observability can add production signals when available and enabled. They are optional guidance, not sample resources and not a substitute for application policy logs.

Finish local cleanup:

```bash
python -m expedition_lab cleanup camp4
```

Expected status is `removed`.

## Troubleshooting, cost, and safety

If logs lack a correlation field, stop the exercise because the evidence cannot support the intended join. If a query returns nothing, confirm the time window and field names before lowering a threshold. If logging exposes raw content, restrict access and follow the approved incident process rather than copying it into a ticket.

For optional AWS work, set short retention, query narrow windows, and check current CloudWatch, CloudTrail Lake, and GuardDuty prices. Disable workshop-only logging destinations and verify the bounded log group is removed during [cleanup](../get-started/setup-and-cleanup.md#cleanup-and-verification).

Never trigger a live attack to generate telemetry, retain accidental secrets, disable account-wide controls, or delete evidence outside an approved retention process. Continue to the [Summit](summit.md).
