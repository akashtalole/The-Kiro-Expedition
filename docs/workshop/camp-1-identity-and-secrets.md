# Camp 1: identity and secrets

## Objectives and prerequisites

This camp separates human, agent, and tool identities; applies temporary credentials and least privilege; and treats secret retrieval as a controlled tool operation. Complete [Base Camp](base-camp.md) first. Allow 40 minutes. Local work costs $0; optional AWS cost drivers are Secrets Manager API calls and storage, CloudTrail events, and log retention.

## Threat model and trust boundaries

The synthetic actor proposes archiving `SYN-002` to an unapproved destination. The weakness is letting the agent's apparent confidence substitute for a scoped workload identity and confirmation.

```text
federated human ──assumes──> workshop role
                                  │ scoped delegation
                                  v
agent role ──model only──> tool role ──specific resource ARN──> synthetic record
                                │
                          confirmation boundary
```

Use federation or another temporary credential mechanism in an authorized sandbox. Keep secrets in Secrets Manager, scope `GetSecretValue` to named secrets, restrict KMS use, rotate secrets, and never put values in prompts, code, state files, or logs. The sample stack does not create a secret because the exercise needs none.

This camp maps to [ASI03 Identity & Privilege Abuse](../security-guide/risks/asi03-identity-and-privilege-abuse.md) and [ASI10 Rogue Agents](../security-guide/risks/asi10-rogue-agents.md).

## Local lifecycle

```bash
python -m expedition_lab deploy camp1
python -m expedition_lab attack camp1
python -m expedition_lab secure camp1
python -m expedition_lab attack camp1
python -m expedition_lab validate camp1
python -m expedition_lab cleanup camp1
```

Expected progression:

```text
deploy   status=ready     synthetic=true
attack   status=observed  consequential action lacked scoped confirmation
secure   status=secured   external principal/tool/scope checks enabled
attack   status=blocked   reason=confirmation_required
validate status=passed
cleanup  status=removed
```

The policy allows only `workshop-user`, fixed tool names, and `SYN-001` or `SYN-002`. It applies a request budget and emergency stop. These checks run outside model text. Review the checked IAM policy at `examples/iam/agent-tool-policy.json` in the repository; its exact Lambda and S3 ARNs illustrate resource scoping and are placeholders, not deployable account values.

## Optional AWS review, not a live attack

Synthesize the secure stack without credentials:

```bash
npx cdk synth --app "python infra/app.py" \
  --context aws_region=us-east-1 \
  --context foundation_model=amazon.nova-lite-v1:0
```

Inspect the generated agent and tool roles. Confirm there is no `Action: "*"`, no `Resource: "*"`, and no managed administrator policy. The Lambda role is separate from the Bedrock agent role. Validate any adapted IAM policy with IAM Access Analyzer before deployment.

The CLI's gated live request demonstrates the acknowledgement format but does not execute CDK:

```bash
python -m expedition_lab deploy camp1 --live \
  --account 111122223333 --region us-east-1 \
  --acknowledge 111122223333:us-east-1
```

Only substitute an authorized sandbox account. The result says `secure-cdk-only`; it never creates vulnerable resources. Actual deployment is optional facilitator work and must use the reviewed template, current pricing, a budget, and temporary credentials.

## Troubleshooting, cleanup, and safety

If local validation fails, run the blocked replay after `secure`. If AWS synthesis requests credentials, stop: the app uses no lookup and should synthesize locally. A missing model context is an intentional failure. If an adapted policy needs `*`, narrow the operation or document and review the unavoidable service limitation rather than broadening it silently.

Local cleanup is the final lifecycle command above. An authorized live cleanup request additionally requires the exact destructive phrase:

```bash
python -m expedition_lab cleanup camp1 --live \
  --account 111122223333 --region us-east-1 \
  --acknowledge 111122223333:us-east-1 \
  --confirm-destroy destroy:111122223333:us-east-1
```

The CLI authorizes only a scoped CDK destroy; it does not delete resources itself. Follow the [cleanup verification](../get-started/setup-and-cleanup.md#cleanup-and-verification). Never use production credentials, paste a secret, or broaden a role to finish the exercise. Continue to [Camp 2](camp-2-tools-and-gateways.md).
