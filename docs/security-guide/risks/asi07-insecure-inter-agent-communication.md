# ASI07 Insecure Inter-Agent Communication

## Scope and distinction

Insecure Inter-Agent Communication occurs when agents exchange unauthenticated, unauthorized, replayable, ambiguous, over-privileged, or sensitive messages. It differs from [ASI03](asi03-identity-and-privilege-abuse.md), which covers identity/privilege generally, and [ASI08](asi08-cascading-failures.md), which covers failure propagation after communication occurs.

## Threat mechanics

A sender is spoofed, delegation exceeds the caller's authority, a valid message is replayed, schemas permit hidden instructions, transport or logs disclose content, or a receiving agent treats peer claims as trusted facts. Multi-agent loops can obscure which principal authorized the final action.

## Safe abuse path

The local `camp4` scenario proposes a fixed synthetic peer message. After `secure`, the consequential message is denied without confirmation and the event retains a correlation ID. It sends no network traffic and accepts no peer endpoint.

## Exposed assets and trust boundaries

Agent identities, transport, routing/gateway, message schemas, delegation tokens, correlation IDs, peer allowlists, conversation state, logs, and tools available to the receiver are exposed. Sender authentication does not authorize the receiver's downstream action.

## Prevention and containment

- Authenticate workload and peer identity; authorize the exact sender, receiver, purpose, action, resource, and delegation depth.
- Use versioned schemas, strict parsing, integrity protection, audience, nonce, timestamp, expiry, and replay protection.
- Carry least authority, not reusable credentials; re-authorize each downstream tool action.
- Treat peer content and tool results as untrusted data with provenance.
- Bound fan-out/depth, apply confirmation to consequential delegation, and support peer/session isolation.

## AWS mapping, prerequisites, and limitations

Bedrock multi-agent collaboration provides supervisor/collaborator patterns, but the workload still owns collaborator selection, delegated authority, data handling, and application authorization. IAM and temporary credentials authenticate AWS calls, not the semantic truth of peer content. AgentCore observability can correlate spans when configured. The sample does not deploy multi-agent collaboration; it models a peer proposal locally.

## Checked example

`examples/agentcore/tool-policy.cedar` illustrates a deny-by-default principal/action/resource decision with isolated-session and confirmation context. It is a conceptual adaptation point and must be validated against the deployed AgentCore schema and peer identity design.

## Telemetry and detection

Record authenticated sender/receiver, audience, message/schema version, nonce/replay result, delegation chain/depth, policy decision, downstream tool, correlation, and outcome. Hypothesis: invalid audience, duplicate nonce, unknown peer, schema failure, unusual fan-out/depth, or a peer message followed by denied consequential action signals abuse.

## Response

Reject the message, isolate sender and receiver sessions, revoke delegated credentials, stop new delegation, preserve redacted message metadata and policy versions, and trace downstream actions. Correct trust/schema/policy, rotate keys if exposed, and replay known synthetic messages before restoring peers.

## Review checklist

- [ ] Every peer is authenticated and allowlisted for a specific purpose.
- [ ] Messages enforce audience, expiry, nonce, schema, size, and integrity.
- [ ] Delegation never exceeds the original authenticated authority.
- [ ] Receivers re-authorize tool actions and distrust peer claims/content.
- [ ] Fan-out/depth limits, replay detection, isolation, and peer revocation are tested.

## Residual risk

An authenticated peer can be compromised or mistaken, and common dependencies can fail together. Semantic instructions can pass schema validation. Keep receiver authority narrow and preserve end-to-end provenance.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [Bedrock multi-agent collaboration](https://docs.aws.amazon.com/bedrock/latest/userguide/agents-multi-agent-collaboration.html)
- [AgentCore IAM guidance](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/security-iam.html)
- [AgentCore observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html)

## Workshop links

Practice correlated peer-message denial and response in [Camp 4](../../workshop/camp-4-observability-and-response.md).
