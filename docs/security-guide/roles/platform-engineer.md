# Platform engineer path

Platform engineers provide secure defaults and prevent one agent, tenant, or failure from becoming an account-wide event. Read the [baseline](../baseline.md), [reference architecture](../reference-architecture.md), and [AWS control matrix](../aws-control-matrix.md), then focus on:

- [ASI03 Identity & Privilege Abuse](../risks/asi03-identity-and-privilege-abuse.md)
- [ASI04 Agentic Supply Chain Vulnerabilities](../risks/asi04-agentic-supply-chain-vulnerabilities.md)
- [ASI07 Insecure Inter-Agent Communication](../risks/asi07-insecure-inter-agent-communication.md)
- [ASI08 Cascading Failures](../risks/asi08-cascading-failures.md)
- [ASI10 Rogue Agents](../risks/asi10-rogue-agents.md)

## Platform decisions

Separate human, orchestration, model, and tool identities. Prefer temporary credentials, resource-scoped permissions, isolated sessions, private encrypted stores, bounded concurrency, and explicit egress. Validate policies with IAM Access Analyzer. Pin dependencies and preserve build provenance. Centralize redacted decision telemetry, restrict log access, and set retention intentionally.

The sample CDK stack implements a private encrypted bucket, encrypted table, bounded logs, scoped roles, confirmation, and a Guardrail. AgentCore Runtime, Gateway, Policy, Memory, observability, GuardDuty AI Protection, and Inspector scanning are optional production considerations, not resources deployed by this sample.

Use the [operations checklist](../review-checklists.md#operations-review) and practice identity controls in [Camp 1](../../workshop/camp-1-identity-and-secrets.md) and telemetry in [Camp 4](../../workshop/camp-4-observability-and-response.md).
