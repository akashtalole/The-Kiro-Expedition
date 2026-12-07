# Builder path

Builders own the point where model proposals become application actions. Read the [baseline](../baseline.md), [reference architecture](../reference-architecture.md), and these risks first:

1. [ASI01 Agent Goal Hijack](../risks/asi01-agent-goal-hijack.md)
2. [ASI02 Tool Misuse & Exploitation](../risks/asi02-tool-misuse-and-exploitation.md)
3. [ASI05 Unexpected Code Execution](../risks/asi05-unexpected-code-execution.md)
4. [ASI06 Memory & Context Poisoning](../risks/asi06-memory-and-context-poisoning.md)

## Build decisions

- Represent instructions and untrusted data separately; validate every input and tool result.
- Keep authorization outside prompts. Deny unknown principals, tools, arguments, and resources.
- Use typed schemas, fixed operation names, bounded values, idempotency keys, timeouts, and budgets.
- Require confirmation for consequential operations and re-authorize after confirmation.
- Attach source, tenant, session, classification, and validation metadata to memory.
- Emit redacted correlation, principal, policy decision, tool, and outcome fields.

Use `examples/python/authorize_tool.py`, `examples/agentcore/tool-policy.cedar`, and the constrained action schema as reviewed starting points. They use synthetic identifiers and are not drop-in production policy. Run the [design and code checklists](../review-checklists.md#design-review) before release, then practice in [Camp 2](../../workshop/camp-2-tools-and-gateways.md) and [Camp 3](../../workshop/camp-3-prompt-and-data.md).
