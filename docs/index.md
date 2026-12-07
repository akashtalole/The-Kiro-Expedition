# The Kiro Expedition

Build safer agentic AI systems on AWS through a progressive expedition and a practical security guide.

<div class="expedition-card" markdown>

**Default mode:** local simulation, synthetic data, no AWS credentials.

**Cloud mode:** secure by default, sandbox-only, temporary credentials, explicit opt-in and cleanup.

</div>

## Why this expedition

Agentic systems combine model behavior with identities, tools, memory, data, and autonomous workflows. A prompt-only defense cannot govern those boundaries. The expedition teaches participants to place authorization, validation, containment, telemetry, and human confirmation around the model.

The material follows the official OWASP Top 10 for Agentic Applications for 2026 and maps risks to AWS controls without claiming that one service eliminates a risk. Every AWS mapping states its role and limitations.

## Choose a route

- **Hands-on learner:** review [prerequisites](get-started/prerequisites.md), then follow the [Workshop expedition route](workshop/index.md).
- **Builder or reviewer:** start at the [Security Guide route](security-guide/index.md) and use its role-based paths as they are added.
- **Platform or security team:** read the [architecture](get-started/architecture.md) and [cost and safety rules](get-started/cost-and-safety.md) before enabling any AWS action.

## Expedition map

```text
Preparation
  ├── prerequisites and sandbox boundary
  ├── architecture and trust boundaries
  └── cost, safety, setup, and cleanup
          │
          v
Workshop camps ───────────────> Summit validation
  │                                  │
  └── risk cross-links               └── evidence and cleanup
          │
          v
AWS Agentic Security Guide
  ├── role paths and minimum baseline
  ├── OWASP ASI01–ASI10 risk pages
  └── control mappings, detection, response, and reviews
```

## Safety before speed

Complete [Cost and safety](get-started/cost-and-safety.md) before a lab. Use a dedicated sandbox, federated temporary credentials, budgets, least privilege, and synthetic data. Local simulation remains the default. A live or destructive action must state its account and Region and require a separate confirmation.

## What exists now

This foundation release provides the strict site shell, setup guidance, source register, and automated documentation checks. The workshop camps and the substantive Security Guide pages will replace the clearly marked route placeholders in later features.
