# Reusable review checklists

Copy these lists into the system's review record and attach evidence. A checked box without evidence and an owner is incomplete.

## Design review

- [ ] Purpose, prohibited actions, owner, users, autonomy level, and data classes are recorded.
- [ ] Input, model, identity, tool, code, memory, peer, data, and telemetry boundaries are diagrammed.
- [ ] Model output is an untrusted proposal; authorization runs outside the prompt.
- [ ] Consequential actions require confirmation, current-state re-authorization, and rollback where feasible.
- [ ] Tenant/session isolation, memory provenance, retention, and deletion are defined.
- [ ] Timeouts, retry/depth/rate/cost limits, idempotency, circuit breaker, and emergency stop are assigned.
- [ ] Residual risks and assumptions have named approvers and expiry dates.

## Code and policy review

- [ ] Tool names, arguments, types, lengths, enums, and output schemas are allowlisted.
- [ ] Unknown principal, tool, argument, resource, provenance, or policy error denies by default.
- [ ] IAM and resource policies are scoped and validated; temporary credentials are used.
- [ ] No model-generated shell or code reaches an interpreter unless explicitly isolated and approved.
- [ ] Dependencies, images, models, prompts, schemas, and policies are pinned or versioned and scanned.
- [ ] Tests cover positive and negative authorization, injection, cross-tenant, replay, timeout, budget, and stop paths.
- [ ] Logs redact secrets and sensitive content before persistence.

## Operations review

- [ ] Inventory links agent/version to identity, tools, stores, dependencies, owner, and environment.
- [ ] Alerts name a hypothesis, required fields, threshold, owner, and containment action.
- [ ] Access, policy, model, prompt, tool, and dependency changes are reviewed and auditable.
- [ ] Cost, latency, error, retry, fan-out, and denied-action limits are monitored.
- [ ] Emergency stop, credential revocation, rollback, backup/restore, and cleanup are exercised.
- [ ] Model logs, traces, CloudTrail, and security findings have approved access and retention.

## Incident review

- [ ] Confirm account, Region, tenant, session, correlation, principal, version, policy, tool, and scope.
- [ ] Contain the smallest affected boundary and preserve unrelated availability.
- [ ] Preserve authorized redacted evidence, versions, timestamps, hashes, and query text.
- [ ] Check poisoned memory/context, identity drift, dependency change, peer replay, and cascade indicators.
- [ ] Recover through clean state and synthetic blocked-path validation before gradual restoration.
- [ ] Record notification, legal/privacy, lessons, owners, deadlines, and residual risk.

## Risk and governance review

- [ ] The adoption stage and evidence meet the [staged criteria](adoption.md).
- [ ] Organizational, sample, and optional AWS controls are distinguished.
- [ ] An accountable person accepts each exception with scope, compensating controls, and expiry.
- [ ] Human-facing output states uncertainty and requires source verification for consequential decisions.
- [ ] Periodic review and retirement triggers include model, prompt, tool, policy, dependency, and data changes.

Use the [workshop crosswalk](workshop-crosswalk.md) to select a safe validation exercise.
