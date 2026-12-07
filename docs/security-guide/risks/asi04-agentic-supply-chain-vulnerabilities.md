# ASI04 Agentic Supply Chain Vulnerabilities

## Scope and distinction

Agentic Supply Chain Vulnerabilities arise from compromised, untrusted, obsolete, or unverifiable models, prompts, tools, plugins, packages, images, schemas, policies, data, and deployment artifacts. Unlike [ASI06](asi06-memory-and-context-poisoning.md), the weakness enters through a supplied component or release path rather than runtime memory alone.

## Threat mechanics

A dependency update adds malicious behavior, a model or prompt alias changes without review, a tool schema redirects calls, poisoned evaluation data hides regressions, or build/deployment permissions permit artifact replacement. Agents amplify supply-chain impact because supplied components can influence planning and invoke tools.

## Safe abuse path

Do not introduce a malicious package. Review the repository's lock file, bounded Python dependencies, immutable workflow action pins, fixed action schema, and credential-free CDK synthesis. In a local copy, reason about which tests and approvals would fail if a schema added a new operation; do not fetch or execute unknown artifacts.

## Exposed assets and trust boundaries

Source repositories, package registries, model identifiers, prompt stores, tool catalogs, container images, CI runners, build attestations, policies, evaluation sets, deployment roles, and update channels are exposed.

## Prevention and containment

- Inventory and version models, prompts, tools, schemas, policies, data sets, packages, images, and owners.
- Pin immutable artifacts where practical; verify origin, signatures/checksums, licenses, and provenance.
- Use isolated, least-privilege builds without production credentials; scan dependencies and deployed code.
- Require review and synthetic security regression tests for component or alias changes.
- Roll out gradually, monitor by version, retain rollback artifacts, and define revocation.

## AWS mapping, prerequisites, and limitations

Inspector can scan supported Lambda functions and dependencies when enabled. IAM and repository controls can separate build and deploy authority. CloudTrail can record relevant control-plane changes. These controls do not verify model behavior, prompt intent, all transitive services, or external data quality. Organizations must govern model identifiers/aliases, prompt versions, tool registration, and evaluation provenance.

## Checked example

`package-lock.json`, `pyproject.toml`, immutable GitHub Actions pins, `infra/openapi/action-group.yaml`, and the tested examples form the repository evidence. `python -m pip_audit`, Bandit, tests, and CDK assertions cover only known classes and declared artifacts; passing scans do not prove absence of compromise.

## Telemetry and detection

Record agent, model, prompt, schema, policy, package/image, and deployment versions with each release and policy event. Hypothesis: an unapproved version, digest, model alias, tool registration, or behavior shift immediately after a component change indicates supply-chain risk. Alert on control-plane changes outside the approved pipeline.

## Response

Stop rollout, disable affected tool/version, preserve artifacts and provenance, revoke compromised build/deploy credentials, compare known-good digests and behavior, and rebuild from reviewed sources. Test a clean synthetic release before gradual restoration and notify upstream maintainers through approved channels.

## Review checklist

- [ ] Every executable or behavior-shaping component has an owner, source, version, and update policy.
- [ ] Builds are isolated and cannot read production secrets.
- [ ] Dependency, static, schema, policy, and infrastructure tests run before release.
- [ ] Runtime telemetry identifies the exact deployed versions.
- [ ] Rollback, revocation, and upstream incident procedures are exercised.

## Residual risk

Signed or scanned artifacts can still contain logic flaws or malicious behavior, and managed model internals may not be independently inspectable. Compromise of a trusted issuer can preserve valid provenance. Limit runtime authority and monitor behavior by version.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [AWS Prescriptive Guidance for agentic AI security](https://docs.aws.amazon.com/prescriptive-guidance/latest/agentic-ai-security/best-practices.html)
- [Amazon Inspector Lambda scanning](https://docs.aws.amazon.com/inspector/latest/user/scanning-lambda.html)
- [AWS Agentic AI Lens security guidance](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/security.html)

## Workshop links

Review the fixed, tested tool contract in [Camp 2](../../workshop/camp-2-tools-and-gateways.md) and verify version-aware evidence and containment in [Camp 4](../../workshop/camp-4-observability-and-response.md).
