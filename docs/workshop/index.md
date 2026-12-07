# Workshop expedition route

The Kiro Expedition is a progressive, defensive workshop for builders, platform engineers, and security teams. Every camp uses repository-owned scenarios and synthetic records. AWS credentials are unnecessary for the main route.

## Route

| Stage | Focus | Time | Local cost |
| --- | --- | ---: | ---: |
| [Base Camp](base-camp.md) | Threat model and trust boundaries | 25 min | $0 |
| [Camp 1](camp-1-identity-and-secrets.md) | Identity, temporary credentials, secrets | 40 min | $0 |
| [Camp 2](camp-2-tools-and-gateways.md) | Tool authorization and confirmation | 45 min | $0 |
| [Camp 3](camp-3-prompt-and-data.md) | Prompt, data, and memory provenance | 45 min | $0 |
| [Camp 4](camp-4-observability-and-response.md) | Detection, containment, evidence | 45 min | $0 |
| [Summit](summit.md) | Bounded red-team/blue-team exercise | 60 min | $0 |

Complete the camps in order. Each lifecycle is:

```text
synthetic fixture
      │ untrusted
      v
deploy local marker → attack observation → secure deterministic policy
                                              │
                                              v
cleanup ← validate evidence ← blocked replay
```

`deploy` creates an isolated marker under `.expedition-state/<scenario>/`. `attack` refuses to run without that marker. The first attack records a harmless vulnerable observation. `secure` enables controls outside the prompt. Repeating `attack` proves the action is denied, and `validate` checks that evidence before cleanup.

## Shared safety boundary

- Use only `SYN-001`, `SYN-002`, and the inert untrusted document supplied in `labs/fixtures/`.
- Never paste credentials, production identifiers, personal data, or private prompts into a lab.
- Never publish the local vulnerable simulation or point it at a network target.
- The optional CDK template is secure by default. No command creates a vulnerable AWS mode.
- Stop on any unexpected principal, account, Region, resource, or non-synthetic value.

Read [prerequisites](../get-started/prerequisites.md), [cost and safety](../get-started/cost-and-safety.md), and [setup and cleanup](../get-started/setup-and-cleanup.md) first. Use the integrated [Security Guide](../security-guide/index.md) for role paths, AWS mappings, detection guidance, and substantive OWASP risk reviews.

## Optional secure AWS architecture

The repository can synthesize, without credentials, a private encrypted S3 bucket, encrypted DynamoDB table with point-in-time recovery, bounded log group, scoped Lambda tool, Bedrock Guardrail, and Bedrock Agent action group. The action schema sets `x-requireConfirmation: ENABLED`. Synthesis does not create resources:

```bash
npx cdk synth --app "python infra/app.py" \
  --context aws_region=us-east-1 \
  --context foundation_model=amazon.nova-lite-v1:0
```

Live deployment is outside the local workshop route. If an authorized facilitator chooses it, first review current [cost and safety rules](../get-started/cost-and-safety.md), model availability, IAM permissions, and the generated CloudFormation template. The lab CLI accepts live requests only with an exact account and Region acknowledgement; it never runs a live attack or invokes CDK on the reader's behalf.
