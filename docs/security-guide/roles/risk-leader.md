# Risk and governance leader path

Risk leaders define acceptable autonomy, accountable owners, evidence, and exception limits. Read the [minimum baseline](../baseline.md), [staged adoption path](../adoption.md), and [AWS control matrix](../aws-control-matrix.md).

## Governance decisions

For every agent, record its owner, approved purpose, data classes, tools, identities, autonomy level, confirmation points, cost and rate limits, dependencies, monitoring owner, emergency-stop authority, recovery target, and retirement process. Require a named approver for exceptions and an expiry date. Treat model, prompt, tool, memory, and policy changes as governed releases.

Assurance should combine architecture review, policy and schema tests, synthetic misuse tests, dependency evidence, detection exercises, incident drills, and periodic access review. No AWS service or OWASP mapping proves that a workload is safe. Residual risk includes model error, novel injection, compromised upstreams, operator error, missed telemetry, and correlated provider or dependency failure.

Use the [risk acceptance checklist](../review-checklists.md#risk-and-governance-review), then review all [ten risks](../index.md#owasp-top-10-for-agentic-applications-for-2026). The [Summit](../../workshop/summit.md) provides evidence for a bounded tabletop and technical control review.
