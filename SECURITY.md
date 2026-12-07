# Security policy

## Reporting a vulnerability

Do not open a public issue for a suspected vulnerability. Use the repository's [private vulnerability reporting form](https://github.com/akashtalole/The-Kiro-Expedition/security/advisories/new). Include the affected path or commit, impact, safe reproduction conditions, and suggested mitigation. Remove credentials, account identifiers, personal data, and model transcripts from the report.

Maintainers should acknowledge a report, validate it in an isolated environment, agree on disclosure timing with the reporter, and publish remediation guidance when a fix is available. No response-time guarantee is made for this educational project.

## Supported content

Security fixes target the current `main` branch. Workshop examples intentionally model unsafe decisions only in a marked, local simulation using synthetic fixtures. That behavior is not a vulnerability unless it escapes the simulation boundary, becomes reachable without explicit consent, or affects the secure-by-default cloud path.

## Safe research boundaries

- Test only systems and AWS accounts you own or are explicitly authorized to assess.
- Do not use real secrets, production data, denial-of-service techniques, persistence, or public vulnerable endpoints.
- Do not deploy or attack workshop resources from an untrusted pull request.
- Stop if the observed target, account, region, or permissions differ from the authorized scope.
