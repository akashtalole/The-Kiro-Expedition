# Architecture and trust boundaries

The expedition separates an intentionally vulnerable local simulation from a secure-by-default AWS architecture. No workshop step deploys a deliberately vulnerable public cloud resource.

## Reference flow

```text
Untrusted inputs                         Controlled AWS boundary
┌─────────────────────┐                 ┌──────────────────────────────────────┐
│ synthetic user text │                 │ authenticated participant            │
│ synthetic documents │                 │              │ temporary identity    │
└──────────┬──────────┘                 │              v                       │
           │ untrusted                  │ agent/orchestrator                    │
           v                            │   │ model request + guarded context   │
┌─────────────────────┐                 │   ├──────────────> Amazon Bedrock     │
│ local lab simulator │                 │   │                                  │
│ marked unsafe state │                 │   v                                  │
│ deterministic policy│                 │ policy + per-tool authorization      │
└──────────┬──────────┘                 │   │ confirmation for consequences     │
           │ structured events          │   v                                  │
           v                            │ scoped Lambda tools ──> synthetic data│
┌─────────────────────┐                 │   │                                  │
│ local evidence only │                 │   v                                  │
└─────────────────────┘                 │ CloudTrail/CloudWatch audit evidence │
                                        └──────────────────────────────────────┘
```

## Trust boundaries

1. **Input boundary:** user text, retrieved documents, tool output, and agent messages are untrusted data. Validation and provenance checks occur before they influence actions or durable memory.
2. **Model boundary:** a model proposes content and actions. It does not grant permission. Deterministic policy code authorizes each tool call outside the prompt.
3. **Identity boundary:** human, workload, and tool identities use temporary credentials and separate least-privilege permissions.
4. **Tool boundary:** schemas constrain inputs and outputs. Consequential operations require explicit confirmation and support idempotency, rate limits, and budget limits.
5. **Data and memory boundary:** synthetic data is classified, scoped, encrypted, and separated by session. Durable memory records provenance.
6. **Observability boundary:** logs contain decisions and correlation identifiers but redact secrets and sensitive payloads.

## AWS components

The environment-agnostic Python CDK stack includes an Amazon Bedrock Agent and Guardrail, a scoped Lambda action, encrypted private S3 and DynamoDB storage, a bounded CloudWatch log group, and explicit IAM roles. The action schema requires confirmation for its consequential synthetic archive operation. Optional production guidance discusses Amazon Bedrock AgentCore and GuardDuty AI Protection; the sample does not deploy those services.

Guardrails can filter or assess content, but they do not authorize tools or eliminate prompt injection. IAM constrains AWS API access, but application policy must still decide whether a requested business action is appropriate.

Continue with [Cost and safety](cost-and-safety.md) before setting up the project.
