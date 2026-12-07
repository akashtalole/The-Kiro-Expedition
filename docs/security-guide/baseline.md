# Minimum security baseline

Apply this baseline before an agent can call tools or retain memory. Controls implemented by this repository are marked **sample**. Services discussed but not deployed are **optional AWS**. Process controls are **organizational**.

## Required controls

| Boundary | Minimum requirement | Ownership |
| --- | --- | --- |
| Purpose | Named owner, approved use, prohibited actions, data classes, autonomy level | Organizational |
| Identity | Separate human/agent/tool identities; temporary credentials; least privilege; no secrets in prompts | Sample pattern + organizational |
| Input | Treat prompts, retrieval, tool output, peer messages, and memory as untrusted data | Sample simulation + application |
| Tool | Fixed schema; external deny-by-default authorization; resource scope; confirmation for consequence | Sample |
| Execution | No model-generated shell/code; isolated runtime if code is an approved requirement | Sample prohibition; optional AWS isolation |
| Memory | Tenant/session isolation, provenance, validation state, encryption, retention and deletion | Sample policy concept + application |
| Resilience | Timeout, retry cap, rate/cost budget, idempotency, circuit breaker, emergency stop | Sample local policy + platform |
| Telemetry | Correlation, principal, decision, tool, outcome; redact before persistence | Sample |
| Supply chain | Pin and scan dependencies; review prompts, models, schemas, policies, and deployment changes | Repository + organizational |
| Response | Named on-call, scoped containment, evidence handling, recovery test | Organizational |

## Release evidence

- Threat model identifies assets, actors, entry points, trust boundaries, consequences, and controls.
- Tests prove unknown principals, tools, arguments, resources, untrusted memory, and missing confirmation fail closed.
- IAM and resource policies are reviewed and validated; secrets and dependency scans pass.
- Detection hypotheses have fields, thresholds, owners, and response actions.
- An emergency stop and rollback have been exercised with synthetic data.
- Cleanup, retention, and decommissioning have owners.

Bedrock Guardrails can contribute content and sensitive-information controls. They do not satisfy tool authorization, memory provenance, or the complete baseline. Continue with [staged adoption](adoption.md) and the [review checklists](review-checklists.md).
