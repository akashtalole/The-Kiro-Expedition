# Workshop crosswalk

The workshop uses fixed synthetic scenarios. It demonstrates control mechanics, not exploitability of a live AWS workload.

| Risk | Best exercise | Evidence to retain |
| --- | --- | --- |
| [ASI01 Agent Goal Hijack](risks/asi01-agent-goal-hijack.md) | [Camp 3](../workshop/camp-3-prompt-and-data.md), [Summit](../workshop/summit.md) | Source/provenance decision and blocked replay |
| [ASI02 Tool Misuse & Exploitation](risks/asi02-tool-misuse-and-exploitation.md) | [Base Camp](../workshop/base-camp.md), [Camp 2](../workshop/camp-2-tools-and-gateways.md) | Typed request and external authorization denial |
| [ASI03 Identity & Privilege Abuse](risks/asi03-identity-and-privilege-abuse.md) | [Camp 1](../workshop/camp-1-identity-and-secrets.md) | Principal, resource scope, confirmation denial |
| [ASI04 Agentic Supply Chain Vulnerabilities](risks/asi04-agentic-supply-chain-vulnerabilities.md) | [Camp 2](../workshop/camp-2-tools-and-gateways.md) | Reviewed schema, locked dependencies, synth output |
| [ASI05 Unexpected Code Execution](risks/asi05-unexpected-code-execution.md) | [Camp 2](../workshop/camp-2-tools-and-gateways.md) | Fixed operation schema and no interpreter path |
| [ASI06 Memory & Context Poisoning](risks/asi06-memory-and-context-poisoning.md) | [Camp 3](../workshop/camp-3-prompt-and-data.md) | Provenance rejection and redacted log |
| [ASI07 Insecure Inter-Agent Communication](risks/asi07-insecure-inter-agent-communication.md) | [Camp 4](../workshop/camp-4-observability-and-response.md) | Peer proposal, correlation, confirmation denial |
| [ASI08 Cascading Failures](risks/asi08-cascading-failures.md) | [Camp 4](../workshop/camp-4-observability-and-response.md), [Summit](../workshop/summit.md) | Budget/stop controls and response decision |
| [ASI09 Human-Agent Trust Exploitation](risks/asi09-human-agent-trust-exploitation.md) | [Base Camp](../workshop/base-camp.md), [Camp 3](../workshop/camp-3-prompt-and-data.md) | Human verification rule and bounded output |
| [ASI10 Rogue Agents](risks/asi10-rogue-agents.md) | [Camp 1](../workshop/camp-1-identity-and-secrets.md), [Camp 4](../workshop/camp-4-observability-and-response.md), [Summit](../workshop/summit.md) | Versioned identity, anomaly evidence, containment |

For every exercise, run `deploy → attack → secure → attack → validate → cleanup`. The first observation is allowed only inside the marked local simulation. Never use live targets, real secrets, production data, or a vulnerable AWS deployment.
