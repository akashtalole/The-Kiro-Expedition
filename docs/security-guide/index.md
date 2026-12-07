# AWS agentic security guide route

The Security Guide is a clearly separated section of this integrated site. A later feature will add role paths, baseline and adoption guidance, AWS control mappings, detection and response material, review checklists, and substantive pages for every official OWASP Top 10 for Agentic Applications for 2026 risk.

The workshop links here provisionally so every camp has a valid route while the full risk pages are prepared. Controls discussed in guidance are not necessarily implemented by the sample. The final mappings distinguish sample controls, optional AWS services, and organizational responsibilities. Guardrails do not authorize tools or eliminate prompt injection.

## Provisional workshop risk routes

### ASI01 Agent Goal Hijack {#asi01-agent-goal-hijack}

Practice the input, goal, and external authorization boundaries in [Camp 3](../workshop/camp-3-prompt-and-data.md) and the [Summit](../workshop/summit.md).

### ASI02 Tool Misuse & Exploitation {#asi02-tool-misuse--exploitation}

Practice scoped tools and confirmation in [Base Camp](../workshop/base-camp.md), [Camp 2](../workshop/camp-2-tools-and-gateways.md), and the [Summit](../workshop/summit.md).

### ASI03 Identity & Privilege Abuse {#asi03-identity--privilege-abuse}

Practice identity separation and least privilege in [Camp 1](../workshop/camp-1-identity-and-secrets.md) and the [Summit](../workshop/summit.md).

### ASI04 Agentic Supply Chain Vulnerabilities {#asi04-agentic-supply-chain-vulnerabilities}

The complete guide will cover model, prompt, tool, package, and deployment provenance. The workshop's locked dependencies and checked schemas provide supporting examples.

### ASI05 Unexpected Code Execution {#asi05-unexpected-code-execution}

Practice fixed schemas and a handler that never executes model-generated code in [Camp 2](../workshop/camp-2-tools-and-gateways.md).

### ASI06 Memory & Context Poisoning {#asi06-memory--context-poisoning}

Practice provenance and session boundaries in [Camp 3](../workshop/camp-3-prompt-and-data.md) and the [Summit](../workshop/summit.md).

### ASI07 Insecure Inter-Agent Communication {#asi07-insecure-inter-agent-communication}

Practice authenticated, confirmed peer messaging and correlation in [Camp 4](../workshop/camp-4-observability-and-response.md).

### ASI08 Cascading Failures {#asi08-cascading-failures}

Practice budgets, emergency stop, detection, and containment in [Camp 4](../workshop/camp-4-observability-and-response.md) and the [Summit](../workshop/summit.md).

### ASI09 Human-Agent Trust Exploitation {#asi09-human-agent-trust-exploitation}

Practice treating apparent confidence as untrusted in [Base Camp](../workshop/base-camp.md) and [Camp 3](../workshop/camp-3-prompt-and-data.md).

### ASI10 Rogue Agents {#asi10-rogue-agents}

Practice scoped identity, anomaly evidence, and containment in [Camp 1](../workshop/camp-1-identity-and-secrets.md), [Camp 4](../workshop/camp-4-observability-and-response.md), and the [Summit](../workshop/summit.md).

Consult the [primary source register](../reference/sources.md) for the taxonomy and AWS guidance.
