# Detection and response cookbook

A useful signal states the hypothesis, required fields, threshold or comparison, owner, containment action, and known false positives. Log metadata needed for decisions; redact content before persistence.

## Required event fields

`timestamp`, `correlation`, `session`, `agent_version`, `principal`, `decision`, `policy_version`, `tool`, `resource_class`, `confirmation`, `outcome`, `latency`, and `cost_units`. Add tenant or deployment dimensions when authorized. Never make raw prompts or secrets the default alert payload.

## Detection recipes

| Hypothesis | Evidence and test | First response |
| --- | --- | --- |
| Repeated denied tool use | Three or more denied/failed events by principal and tool in five minutes | Freeze the session; verify integration versus misuse |
| Goal/context manipulation | Untrusted source followed by changed plan and sensitive-tool proposal | Quarantine source and memory; require clean-context replay |
| Privilege drift | New role, policy version, resource, or cross-tenant access absent from baseline | Revoke session credentials; restore reviewed policy |
| Peer-message abuse | Invalid issuer/audience, replayed nonce, schema failure, or unusual fan-out/depth | Reject message; isolate peer and stop delegation |
| Cascade | Rising invocation depth, retries, concurrency, latency, or spend with repeated failures | Open circuit breaker; reduce concurrency and budget |
| Rogue behavior | Agent/version produces actions outside approved purpose or after emergency stop | Disable version/identity; preserve evidence and roll back |

The checked `examples/queries/agent-anomalies.logs-insights` implements the repeated-denial hypothesis for the sample event fields. `examples/queries/tool-events-cloudtrail-lake.sql` finds recent Bedrock/Lambda invocations and errors. Replace example data-store names and tune thresholds in an approved environment; queries and retained logs can cost money.

## Response sequence

1. **Triage:** confirm account, Region, tenant, correlation, principal, version, policy, tool, resource class, and whether values are synthetic.
2. **Contain:** set the application emergency stop, revoke affected sessions or temporary credentials, deny risky tools, and cap concurrency. Avoid account-wide disruption unless evidence requires it.
3. **Preserve:** retain authorized redacted events, policy/prompt/dependency versions, query text, timestamps, and hashes with controlled access.
4. **Investigate:** join application decisions with Bedrock traces, Lambda logs, CloudTrail, and optional GuardDuty findings. Treat all logs as sensitive.
5. **Eradicate and recover:** remove poisoned context or dependency, correct policy, replay synthetic negative tests, and restore gradually.
6. **Learn:** update the threat model, threshold, runbook, owner, and residual-risk decision.

Practice the process in [Camp 4](../workshop/camp-4-observability-and-response.md) and the [Summit](../workshop/summit.md).
