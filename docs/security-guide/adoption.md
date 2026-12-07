# Staged adoption

Advance only when the current stage has evidence and an accountable owner. A higher stage adds autonomy and exposure; it does not remove earlier controls.

## Stage 0: inventory and prohibit unowned agents

Inventory agents, models, tools, identities, stores, data classes, owners, and environments. Block production access for unowned experiments. Define incident contacts and prohibited uses.

**Exit evidence:** complete inventory, named owners, approved synthetic evaluation data, and the [baseline](baseline.md) assigned.

## Stage 1: read-only assistant

Allow bounded retrieval from approved, tenant-scoped sources. No consequential tool, durable memory from untrusted content, or model-generated code. Evaluate injection, data disclosure, attribution, and human reliance.

**Exit evidence:** retrieval provenance, access tests, redacted telemetry, content evaluation, and user disclosure.

## Stage 2: confirmed actions

Add narrowly scoped tools behind deterministic authorization, typed schemas, and user confirmation. Use temporary workload credentials and fixed resource scopes. Add idempotency, timeouts, rate/cost limits, and an emergency stop.

**Exit evidence:** negative policy tests, confirmation/re-authorization test, IAM validation, rollback, and synthetic misuse exercise.

## Stage 3: bounded automation

Permit predefined low-impact actions without per-action confirmation only when risk approval specifies scope, budget, reversibility, and monitoring. Isolate sessions and memory. Correlate application policy decisions with AWS outcomes.

**Exit evidence:** canary rollout, service-level and cost alarms, circuit breaker test, response drill, and residual-risk approval.

## Stage 4: multi-agent or code-capable workload

Require authenticated peer contracts, delegated authority limits, cycle/depth caps, sandboxed execution, egress controls, signed/pinned supply chain, and cascade containment. Keep high-impact actions human-approved.

**Exit evidence:** inter-agent threat model, isolation and escape tests, cascade game day, dependency provenance, and executive risk acceptance.

Reassess the stage after any model, prompt, policy, tool, dependency, memory, data-class, or autonomy change. Use the [workshop crosswalk](workshop-crosswalk.md) to rehearse controls without live exposure.
