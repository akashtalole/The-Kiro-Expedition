# AWS agentic security guide

This guide turns the OWASP Top 10 for Agentic Applications for 2026 into AWS design, build, detection, and response decisions. It is part of the same site and repository as the [Kiro Expedition workshop](../workshop/index.md). The workshop is a synthetic learning environment; the guide is an adoption aid, not a certification or complete production architecture.

## Choose a reading path

- [Builder](roles/builder.md): application boundaries, schemas, authorization, memory, and tests.
- [Platform engineer](roles/platform-engineer.md): identity, isolation, service controls, telemetry, and safe defaults.
- [Security and incident responder](roles/security-responder.md): threat models, detections, containment, and evidence.
- [Risk and governance leader](roles/risk-leader.md): ownership, assurance, exceptions, and residual risk.

All teams should agree on the [minimum baseline](baseline.md), select an [adoption stage](adoption.md), and review the [reference architecture](reference-architecture.md). Use the [AWS control matrix](aws-control-matrix.md), [detection and response cookbook](detection-and-response.md), and [review checklists](review-checklists.md) as working aids. The [workshop crosswalk](workshop-crosswalk.md) connects each risk to a safe exercise.

## OWASP Top 10 for Agentic Applications for 2026

1. [ASI01 Agent Goal Hijack](risks/asi01-agent-goal-hijack.md)
2. [ASI02 Tool Misuse & Exploitation](risks/asi02-tool-misuse-and-exploitation.md)
3. [ASI03 Identity & Privilege Abuse](risks/asi03-identity-and-privilege-abuse.md)
4. [ASI04 Agentic Supply Chain Vulnerabilities](risks/asi04-agentic-supply-chain-vulnerabilities.md)
5. [ASI05 Unexpected Code Execution](risks/asi05-unexpected-code-execution.md)
6. [ASI06 Memory & Context Poisoning](risks/asi06-memory-and-context-poisoning.md)
7. [ASI07 Insecure Inter-Agent Communication](risks/asi07-insecure-inter-agent-communication.md)
8. [ASI08 Cascading Failures](risks/asi08-cascading-failures.md)
9. [ASI09 Human-Agent Trust Exploitation](risks/asi09-human-agent-trust-exploitation.md)
10. [ASI10 Rogue Agents](risks/asi10-rogue-agents.md)

## Control model

Treat model output as an untrusted proposal. Deterministic code or policy must authenticate the principal, validate arguments, authorize the specific tool and resource, require confirmation where consequences warrant it, and record the decision. Bedrock Guardrails can filter content and sensitive information, but they do not authorize tools and cannot eliminate prompt injection. Optional AWS services still require configuration, validation, ownership, and monitoring.

Start with the [baseline](baseline.md), then practice its boundaries in [Base Camp](../workshop/base-camp.md).
