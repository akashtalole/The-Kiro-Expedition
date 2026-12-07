# ASI03 Identity & Privilege Abuse

## Scope and distinction

Identity & Privilege Abuse occurs when an agent, user, tool, or peer uses excessive, confused, shared, stale, or stolen authority. It differs from [ASI02](asi02-tool-misuse-and-exploitation.md), where the tool contract is misused, and [ASI10](asi10-rogue-agents.md), where an agent behaves outside its approved purpose even if credentials are valid.

## Threat mechanics

Long-lived credentials appear in prompts or logs, an agent assumes the user's full privilege, a tool role is shared across tenants, delegated identity is lost, or broad IAM permits resources beyond the task. A model may claim an identity or approval that was never authenticated.

## Safe abuse path

The local `camp1` scenario proposes a consequential synthetic archive without scoped confirmation. After `secure`, fixed principal, tool, record, budget, and confirmation checks deny it. No AWS credentials or secrets are used.

## Exposed assets and trust boundaries

Federated user sessions, workload roles, trust policies, temporary credentials, Secrets Manager values, KMS keys, tool roles, resource policies, tenant context, and logs are exposed. Delegation from human to agent and agent to tool must preserve scope.

## Prevention and containment

- Use federation and short-lived workload credentials; separate human, orchestrator, agent, and tool roles.
- Scope actions and resources, add tenant/session conditions where supported, and validate policies.
- Keep secrets out of prompts, model context, source, state, and logs; retrieve them only at the consuming boundary.
- Bind end-user context cryptographically or through trusted session state; ignore model identity claims.
- Review unused access, role trust, cross-account paths, and emergency revocation.

## AWS mapping, prerequisites, and limitations

The sample CDK stack separates Bedrock agent and Lambda roles and scopes resources. AgentCore IAM guidance covers service roles and temporary credentials. Secrets Manager supports managed storage and rotation patterns; IAM Access Analyzer validates policies. These services require correct trust policies, resource policies, KMS scope, Region/account design, and application tenant enforcement. Least-privilege IAM does not decide business authorization by itself.

## Checked example

`examples/iam/agent-tool-policy.json` scopes Lambda invocation and S3 reads to example ARNs. Tests reject wildcard actions/resources. Replace every account, Region, function, bucket, and prefix and validate the resulting policy before use.

## Telemetry and detection

Record authenticated principal, assumed-role session, source identity where available, agent/version, requested resource class, policy decision, and outcome. Hypothesis: a new role, policy version, resource prefix, cross-tenant access, or credential use after session termination signals privilege abuse. Correlate application policy events with CloudTrail.

## Response

Disable the affected session, revoke or expire temporary credentials, narrow role/resource policies, rotate an exposed secret, preserve CloudTrail and redacted application evidence, and inspect successful actions under the identity. Restore with a new scoped session after policy tests pass.

## Review checklist

- [ ] Human, agent, and tool identities are separate and temporary.
- [ ] Trust, identity, resource, KMS, and secret policies are reviewed together.
- [ ] Tenant and end-user context survives delegation without relying on model text.
- [ ] Access Analyzer validation and negative authorization tests pass.
- [ ] Revocation, secret rotation, and access review have owners.

## Residual risk

A correctly scoped identity can still perform a harmful allowed action. Service-level IAM conditions may not express record-level intent, and compromised upstream identity can satisfy authentication. Pair IAM with application policy and confirmation.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [AgentCore IAM guidance](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/security-iam.html)
- [Secrets Manager best practices](https://docs.aws.amazon.com/secretsmanager/latest/userguide/best-practices.html)
- [IAM Access Analyzer policy validation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-validation.html)

## Workshop links

Practice identity separation and scoped confirmation in [Camp 1](../../workshop/camp-1-identity-and-secrets.md), then exercise combined identity and tool policy in the [Summit](../../workshop/summit.md).
