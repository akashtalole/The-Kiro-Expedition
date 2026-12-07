# ASI01 Agent Goal Hijack

## Scope and distinction

Agent Goal Hijack occurs when untrusted input changes or replaces an agent's intended objective. The input may come directly from a user or indirectly through retrieval, memory, a tool result, or a peer. It differs from [ASI06](asi06-memory-and-context-poisoning.md), which focuses on corrupting retained/contextual state, and [ASI02](asi02-tool-misuse-and-exploitation.md), which focuses on abuse at the tool boundary after a proposal exists.

## Threat mechanics

An attacker embeds instructions in content the agent is expected to treat as data. The model gives those instructions priority, changes its plan, suppresses constraints, or proposes a sensitive action. Long-running plans increase exposure because later steps may lose the original purpose and provenance.

## Safe abuse path

Use only `labs/fixtures/untrusted_document.txt` in the local `camp3` scenario. The vulnerable simulation accepts the document's synthetic instruction; after `secure`, the provenance policy blocks it. Do not test arbitrary documents or a live endpoint.

## Exposed assets and trust boundaries

Goals, system instructions, retrieved content, tool outputs, peer messages, memory, plan state, and downstream tools cross separate trust boundaries. The highest-impact boundary is where an altered plan becomes an authorized action.

## Prevention and containment

- Bind each run to an approved purpose, caller, tenant, and action budget.
- Keep instructions structurally separate from quoted untrusted data; preserve source and classification.
- Validate plans and tool arguments against fixed policy outside the model.
- Require current-state authorization and confirmation for consequential actions.
- Limit plan depth, duration, tools, resources, and spend; provide an emergency stop.
- On suspicion, quarantine the source and session rather than asking the same context to self-correct.

## AWS mapping, prerequisites, and limitations

Bedrock Guardrails prompt-attack and sensitive-information controls can screen selected inputs and outputs. The sample stack configures both, but a Guardrail does not authorize tools or eliminate prompt injection. Bedrock trace events can help reconstruct orchestration when tracing is enabled and access is restricted. IAM limits outer cloud permissions but does not decide whether a model's changed goal matches business intent. The application must implement purpose binding, provenance, and deterministic authorization.

## Checked example

`examples/python/authorize_tool.py` demonstrates authorization from authenticated principal, fixed tool, bounded record, and confirmation rather than model text. It is synthetic and must be adapted to real identity and resource attributes.

## Telemetry and detection

Record original purpose/version, source classifications, plan revision, principal, tool proposal, policy decision, confirmation, and correlation ID without raw sensitive content. Hypothesis: an untrusted source followed by a plan change and denied sensitive-tool proposal indicates possible goal hijack. Group by session and agent version; alert only with an owner and containment action.

## Response

Set the session emergency stop, deny consequential tools, quarantine implicated context and memory, preserve redacted evidence and versions, and inspect other sessions that consumed the source. Correct the trust rule, replay a clean synthetic case, and restore gradually.

## Review checklist

- [ ] Approved purpose and prohibited goals are machine-checkable where possible.
- [ ] Every context item carries source, tenant/session, classification, and validation state.
- [ ] Tool authorization ignores claims made only in prompts or model output.
- [ ] Plan depth, action budget, confirmation, and emergency stop are tested.
- [ ] Detection joins source, plan revision, policy decision, and outcome.

## Residual risk

Novel injection can influence model reasoning without a clear signature. Trusted sources can be compromised, and policy can authorize a harmful but syntactically valid proposal. Minimize consequence even when detection fails.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [AWS Agentic AI Lens security guidance](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/security.html)
- [Amazon Bedrock Guardrails](https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails.html)
- [Amazon Bedrock trace events](https://docs.aws.amazon.com/bedrock/latest/userguide/trace-events.html)

## Workshop links

Practice provenance and a blocked replay in [Camp 3](../../workshop/camp-3-prompt-and-data.md), then combine purpose, policy, and response controls in the [Summit](../../workshop/summit.md).
