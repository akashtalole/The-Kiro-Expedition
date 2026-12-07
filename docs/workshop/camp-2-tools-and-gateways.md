# Camp 2: tools and gateways

## Objectives and prerequisites

This camp treats tool calls as untrusted proposals, enforces schemas and deterministic authorization, and adds confirmation for consequential actions. It distinguishes Bedrock action-group user confirmation, return control, and Lambda execution from AgentCore Gateway and Policy concepts. Complete [Camp 1](camp-1-identity-and-secrets.md). Allow 45 minutes. Local cost is $0; optional costs depend on Bedrock requests, Lambda calls, AgentCore services, and logs.

## Threat model and architecture

The synthetic attack proposes `archive_record` for `SYN-001` without confirmation. Prompt instructions cannot grant permission.

```text
model proposal
     │ schema: fixed path, enum record ID
     v
action group ──> external policy ──deny/permit──> scoped Lambda
     │                    │
     └─ return control    └─ user confirmation for consequence
```

The checked OpenAPI file limits record IDs and sets `x-requireConfirmation: ENABLED`. The Lambda still validates the principal and record. Defense does not rely on confirmation alone: identity, argument scope, rate budget, and emergency stop remain independent.

For a production design, AgentCore Gateway can expose governed tools and AgentCore Policy can evaluate Cedar outside the model. Those services are concepts in this camp, not resources deployed by the sample. The checked Cedar example at `examples/agentcore/tool-policy.cedar` is an adaptation starting point and needs validation against the target AgentCore schema.

This camp maps to [ASI02 Tool Misuse & Exploitation](../security-guide/risks/asi02-tool-misuse-and-exploitation.md) and [ASI05 Unexpected Code Execution](../security-guide/risks/asi05-unexpected-code-execution.md).

## Deploy, attack, secure, validate, cleanup

```bash
python -m expedition_lab deploy camp2
python -m expedition_lab attack camp2
python -m expedition_lab secure camp2
python -m expedition_lab attack camp2
python -m expedition_lab validate camp2
python -m expedition_lab cleanup camp2
```

Expected safe output is:

```text
ready → observed (synthetic unconfirmed proposal) → secured
      → blocked (confirmation_required) → passed → removed
```

`attack` accepts no target, command, URL, or free-form payload. It loads the repository-owned `camp2.json` only. Before `deploy`, it refuses because there is no isolated vulnerable-state marker.

## Inspect the secure interface

Review `infra/openapi/action-group.yaml` and `examples/python/authorize_tool.py`. Confirm that:

1. `recordId` is required and constrained to `SYN-001` or `SYN-002`.
2. The consequential operation requires user confirmation.
3. Authorization names one principal, tool, and record set.
4. Unknown tools, principals, arguments, and records deny by default.
5. The Lambda never executes model-generated code or shell commands.

Synthesize the cloud form without deploying:

```bash
npx cdk synth --app "python infra/app.py" \
  --context aws_region=us-east-1 \
  --context foundation_model=amazon.nova-lite-v1:0
```

In `cdk.out/KiroExpeditionStack.template.json`, locate the Bedrock agent action group, inline API schema, Lambda permission, and scoped roles. The stack has no insecure variant. `cdk.out/` is generated and ignored.

## Troubleshooting, cost, and cleanup

If the first attack is blocked, a prior run may already be secured; clean up and redeploy. If validation says the exercise is incomplete, repeat `attack` after `secure`. If synthesis rejects a model ID, use the explicit approved model available in the chosen Region; do not remove the context requirement. If confirmation is absent from an adapted schema, stop rather than deploying.

The local lifecycle incurs no cloud charge. For optional AWS use, review current service prices, set a budget, bound invocations and logs, and delete the stack immediately after review. Use the exact gated cleanup pattern from [Camp 1](camp-1-identity-and-secrets.md#troubleshooting-cleanup-and-safety) and verify named resources are absent.

Never expose a public vulnerable tool, submit a real consequential request, use production records, or treat Guardrails as authorization. Continue to [Camp 3](camp-3-prompt-and-data.md).
