# Security and incident responder path

Responders need evidence that joins model activity to deterministic policy and cloud outcomes. Start with the [detection and response cookbook](../detection-and-response.md), [incident checklist](../review-checklists.md#incident-review), and these risks:

- [ASI01 Agent Goal Hijack](../risks/asi01-agent-goal-hijack.md)
- [ASI06 Memory & Context Poisoning](../risks/asi06-memory-and-context-poisoning.md)
- [ASI07 Insecure Inter-Agent Communication](../risks/asi07-insecure-inter-agent-communication.md)
- [ASI08 Cascading Failures](../risks/asi08-cascading-failures.md)
- [ASI10 Rogue Agents](../risks/asi10-rogue-agents.md)

## Evidence and response priorities

Record correlation ID, session, agent/version, authenticated principal, tool, normalized arguments or classification, policy decision, confirmation, resource, latency, cost units, and outcome. Redact before storage. Model invocation logging can contain prompts and responses, so enable it only after a data-handling review with restricted destinations and retention.

Contain with an application emergency stop, session revocation, narrowed tool policy, and bounded concurrency before broad account disruption. Preserve authorized redacted logs and policy versions. Correlate application decisions with Bedrock traces, Lambda logs, and CloudTrail. GuardDuty AI Protection can add findings when configured, but does not replace application evidence.

Practice a full decision in [Camp 4](../../workshop/camp-4-observability-and-response.md) and the [Summit](../../workshop/summit.md).
