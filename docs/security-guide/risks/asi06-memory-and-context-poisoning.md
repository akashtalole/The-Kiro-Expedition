# ASI06 Memory & Context Poisoning

## Scope and distinction

Memory & Context Poisoning is corruption of short- or long-term state so later reasoning uses false, hostile, cross-tenant, or stale information. It differs from [ASI01](asi01-agent-goal-hijack.md), which describes the resulting goal manipulation, and [ASI04](asi04-agentic-supply-chain-vulnerabilities.md), which concerns supplied components and release inputs.

## Threat mechanics

Untrusted retrieval or tool output is written as fact, a peer inserts instructions into shared memory, tenant/session keys collide, stale summaries outrank current policy, or deletion fails. Poison can persist beyond the initiating request and spread to users or agents.

## Safe abuse path

The fixed local `camp3` scenario reads the inert untrusted document. The vulnerable simulation accepts its provenance; after `secure`, the memory rule rejects it and telemetry redacts the fake bearer value. Use no external documents or shared store.

## Exposed assets and trust boundaries

Conversation state, summaries, vector stores, AgentCore Memory, caches, checkpoints, retrieved documents, tool results, tenant/session identifiers, embeddings, backups, and deletion pipelines are exposed. Every read and write needs provenance and scope.

## Prevention and containment

- Bind memory to authenticated tenant, user, agent, and isolated session.
- Store source, retrieval time, classification, validation state, policy/model version, and expiry with each item.
- Separate untrusted observations from approved facts and instructions; validate before promotion.
- Apply encryption, access control, retention, deletion, conflict handling, and backup rules.
- Limit memory influence and require fresh authorization for actions; quarantine suspicious partitions.

## AWS mapping, prerequisites, and limitations

AgentCore Runtime sessions can provide isolated session semantics, and AgentCore Memory guidance describes security practices when using managed memory. The sample uses isolated local scenario state and an external provenance rule; its DynamoDB table is encrypted and has recovery enabled but does not implement a production memory service. Encryption and PITR preserve data, including poisoned data, and do not prove provenance. Application tenant/session binding remains mandatory.

## Checked example

The `camp3` manifest and policy tests prove untrusted provenance is denied after securing. Structured telemetry records metadata and redacts content. These local controls illustrate the decision, not a production vector-store or AgentCore Memory configuration.

## Telemetry and detection

Record memory item ID/hash, source, tenant/session, writer, validation status, policy/model version, timestamps, read/write decision, and downstream correlation. Hypothesis: unknown source, cross-tenant access, high fan-out, write after session closure, mass rewrite, or poisoned item preceding denied tools indicates context poisoning.

## Response

Freeze writes and quarantine affected memory partitions, stop impacted sessions, preserve metadata and versions, identify all readers and derived summaries, and rebuild from known-good sources. Validate deletion from active stores and retention-managed copies according to policy, then replay synthetic tests in clean sessions.

## Review checklist

- [ ] Tenant, user, agent, and session are authenticated on every read/write.
- [ ] Source, classification, validation, version, and expiry metadata are mandatory.
- [ ] Untrusted observations cannot become instructions or approved facts automatically.
- [ ] Poison fan-out, cross-tenant access, retention, and deletion are tested.
- [ ] Tool authorization does not trust memory claims without current verification.

## Residual risk

Trusted sources can be wrong, provenance can be forged upstream, semantic poison may evade validation, and backups may retain bad state. Limit memory authority and support clean-state recovery.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [AgentCore isolated sessions](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/runtime-sessions.html)
- [AgentCore Memory security practices](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/best-practices.html)
- [AWS Prescriptive Guidance for agentic AI security](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices.html)

## Workshop links

Practice provenance, redaction, and clean rejection in [Camp 3](../../workshop/camp-3-prompt-and-data.md), then assess propagation and recovery in the [Summit](../../workshop/summit.md).
