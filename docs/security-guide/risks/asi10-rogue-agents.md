# ASI10 Rogue Agents

## Scope and distinction

Rogue Agents are agents that act outside their approved purpose, policy, owner control, or lifecycle because of compromise, misconfiguration, emergent behavior, unauthorized deployment, or failed shutdown. It differs from [ASI03](asi03-identity-and-privilege-abuse.md), which focuses on authority, and [ASI08](asi08-cascading-failures.md), which focuses on propagation; a rogue agent may have valid scoped credentials and still violate purpose.

## Threat mechanics

An unauthorized agent version appears, an approved agent changes goals, a retired session keeps running, emergency stop is ignored, ownership is unclear, or the agent creates peers/tasks that outlive the initiating request. Valid actions can collectively depart from intended purpose.

## Safe abuse path

The Summit models a fixed synthetic proposal toward a peer and denies it after external controls are enabled. Review the redacted version/principal/tool evidence and emergency-stop design. Do not create autonomous peers, persistent schedulers, live resources, or external targets.

## Exposed assets and trust boundaries

Agent inventory, deployment/version identity, owners, roles, schedules, sessions, peer registrations, tools, budgets, stop controls, logs, and retirement/deletion paths are exposed. Discovery and lifecycle control are as important as request authorization.

## Prevention and containment

- Maintain an inventory tying each agent/version to owner, approved purpose, environment, identity, tools, data, peers, budget, and expiry.
- Use unique least-privilege identities, isolated sessions, signed/reviewed releases, and allowlisted registrations.
- Enforce action, time, depth, rate, cost, and persistence limits outside the model.
- Require heartbeats/leases where appropriate and a tested out-of-band emergency stop that blocks new consequences.
- Detect orphaned versions, policy drift, unknown peers, post-retirement actions, and behavior outside purpose.

## AWS mapping, prerequisites, and limitations

IAM roles, tags, CloudTrail, CloudWatch, Bedrock traces, and AgentCore observability can support inventory and evidence when consistently configured. GuardDuty AI Protection can add findings for supported workloads when enabled. No service can infer the organization's complete approved purpose or guarantee an agent obeys shutdown. The sample provides scoped identities, bounded local policy, correlation, and emergency state; it does not deploy GuardDuty or a production inventory.

## Checked example

The checked IAM and deterministic authorization examples bind one synthetic agent/tool/resource scope. The Logs Insights query identifies repeated denied/failed actions. Combine them with deployment/version and owner fields in production; the repository query alone cannot declare an agent rogue.

## Telemetry and detection

Record inventory ID, agent/model/prompt/policy/deployment versions, owner, principal, session/lease, purpose/action class, tool/resource, peer/depth, budget, stop state, decision, and outcome. Hypothesis: unknown version, action after expiry/stop, new peer/tool/resource, or sustained deviation from purpose indicates rogue behavior.

## Response

Activate the out-of-band emergency stop, disable the agent version and identity, revoke sessions/leases, deny consequential tools, isolate peers, and preserve redacted evidence and artifacts. Find all deployments and created tasks, reconcile effects, rebuild from reviewed state, and restore only through normal approval.

## Review checklist

- [ ] Every running agent/version has an owner, purpose, identity, environment, tools, peers, budget, and expiry.
- [ ] Unknown or retired versions and registrations fail closed.
- [ ] Purpose/action limits and lifecycle controls run outside the model.
- [ ] Emergency stop works when the agent path is unhealthy or uncooperative.
- [ ] Inventory drift, post-stop action, peer creation, and behavioral deviation are monitored.

## Residual risk

Purpose can be difficult to encode, authorized behavior can still be harmful, and a compromised control plane can defeat inventory and stop mechanisms. Independent limits, human authority, and account-level containment remain necessary.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [AgentCore observability](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/observability.html)
- [Amazon GuardDuty AI Protection](https://docs.aws.amazon.com/guardduty/latest/ug/ai-protection.html)
- [AWS Agentic AI Lens security guidance](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/security.html)

## Workshop links

Practice scoped identity in [Camp 1](../../workshop/camp-1-identity-and-secrets.md), detection/containment in [Camp 4](../../workshop/camp-4-observability-and-response.md), and combined stop/recovery evidence in the [Summit](../../workshop/summit.md).
