# Reference architecture

This text architecture separates probabilistic reasoning from deterministic enforcement. It is a pattern, not a deployable template.

```text
federated user                         security operations
     │ authenticated request                 ^ alerts/evidence
     v                                       │ redacted correlation
API/session boundary ──> agent orchestrator ─┼──> telemetry pipeline
                              │ proposal      │
             untrusted context │              │ policy decision
retrieval/memory ─────────────>│              v
                              └──> authorization gateway
                                      │ identity + tool + args
                                      │ resource + confirmation
                              deny <--┤<-- rate/budget/emergency stop
                                      │ permit
                                      v
                              isolated tool runtime
                                      │ scoped temporary role
                                      v
                         private synthetic/approved resources
```

## Trust boundaries

1. **User/session:** authenticate the caller, bind tenant and session, and limit request size/rate.
2. **Context:** label system instructions separately from untrusted user, retrieval, memory, peer, and tool content.
3. **Model:** accept model output only as a proposal conforming to a fixed schema.
4. **Authorization:** evaluate principal, action, resource, arguments, confirmation, provenance, budget, and emergency state outside the model.
5. **Tool runtime:** isolate execution, validate again, use temporary scoped credentials, constrain network/file access, and make actions idempotent where possible.
6. **Data/memory:** encrypt, isolate tenants and sessions, retain provenance, and enforce lifecycle rules.
7. **Telemetry:** redact before storage, correlate decisions to outcomes, and restrict evidence access.

## AWS placement and limitations

IAM roles, resource policies, KMS-backed encryption, CloudWatch, and CloudTrail support several boundaries. Bedrock Agents action confirmation and return control can keep consequential execution under application or user control. AgentCore Runtime sessions, Gateway, Policy, Memory, and observability may provide managed components when available and configured.

Bedrock Guardrails can assess content and sensitive-information patterns at selected calls. They do not authenticate a peer, authorize a tool, validate business state, establish memory provenance, or guarantee resistance to prompt injection. The application still owns those decisions. See the [control matrix](aws-control-matrix.md) and [Camp 2](../workshop/camp-2-tools-and-gateways.md).
