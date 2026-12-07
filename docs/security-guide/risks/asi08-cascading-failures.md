# ASI08 Cascading Failures

## Scope and distinction

Cascading Failures occur when one agent error, slow dependency, retry, or bad decision propagates through tools, peers, data, cost, or availability. It differs from [ASI07](asi07-insecure-inter-agent-communication.md), which focuses on communication security, and [ASI10](asi10-rogue-agents.md), which focuses on behavior outside approved purpose.

## Threat mechanics

Unbounded retries amplify a dependency failure, agents trigger each other in a loop, partial success creates inconsistent state, shared queues or quotas exhaust, bad context fans out, or automated remediation worsens the event. Probabilistic plans can vary, making conventional retry assumptions unsafe.

## Safe abuse path

The `camp4` and `summit` local scenarios model one synthetic peer proposal and a bounded denial. Inspect request-budget and emergency-stop behavior; do not create load, loops, network traffic, or AWS resources.

## Exposed assets and trust boundaries

Queues, workflows, agents, peers, tools, databases, quotas, concurrency, budgets, retries, timeouts, circuit breakers, idempotency records, and monitoring/automation are exposed. Every fan-out edge is a propagation boundary.

## Prevention and containment

- Set per-request and aggregate depth, fan-out, retry, time, concurrency, token, and cost budgets.
- Use deadlines, exponential backoff with jitter, circuit breakers, bulkheads, queues, and load shedding.
- Make effects idempotent or compensatable; distinguish safe retry from human review.
- Validate peer/tool outcomes before propagation and isolate tenants and failure domains.
- Provide an emergency stop that blocks new consequences while preserving evidence and recovery paths.

## AWS mapping, prerequisites, and limitations

AWS service quotas, Lambda reserved concurrency, CloudWatch alarms, and workload isolation can limit infrastructure impact when deliberately configured. AgentCore observability and Bedrock traces can show request paths. These controls do not understand business-level cascade risk or guarantee cost containment. The sample implements a local request budget and emergency stop but does not deploy production alarms or concurrency controls.

## Checked example

`examples/queries/agent-anomalies.logs-insights` groups repeated denials/failures by principal and tool in five-minute bins. It is a starting hypothesis, not a load or cost alarm. The local policy tests cover bounded requests and emergency state.

## Telemetry and detection

Record root correlation, parent/span, depth, fan-out, retry count, deadline, concurrency, tool/dependency, latency, error, cost units, and breaker/budget state. Hypothesis: simultaneous growth in depth/retries/concurrency/latency/spend with repeated failures indicates a cascade. Establish baseline and alert before hard limits.

## Response

Open the circuit breaker, activate the application emergency stop, reduce concurrency and budgets, isolate the failing dependency/tenant, and stop automated remediation that expands impact. Preserve topology and redacted evidence, reconcile partial effects, repair root cause, and restore one bounded stage at a time.

## Review checklist

- [ ] Depth, fan-out, retry, timeout, concurrency, token, and cost limits are explicit.
- [ ] Effects are idempotent, transactional, or compensatable.
- [ ] Bulkheads prevent one tenant/tool/peer from exhausting shared capacity.
- [ ] Alerts combine errors with propagation, latency, and cost indicators.
- [ ] Emergency stop, partial-state reconciliation, and gradual recovery are exercised.

## Residual risk

Common dependencies, regional service events, shared quotas, and correlated model behavior can cross designed bulkheads. Hard limits can also deny legitimate work. Choose conservative defaults and maintain manual recovery.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [AWS Agentic AI Lens security guidance](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/security.html)
- [AgentCore observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html)
- [Amazon Bedrock trace events](https://docs.aws.amazon.com/bedrock/latest/userguide/trace-events.html)

## Workshop links

Build detection and containment in [Camp 4](../../workshop/camp-4-observability-and-response.md), then make the incident decision and validate cleanup at the [Summit](../../workshop/summit.md).
