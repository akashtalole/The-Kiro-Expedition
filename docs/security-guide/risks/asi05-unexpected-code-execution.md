# ASI05 Unexpected Code Execution

## Scope and distinction

Unexpected Code Execution occurs when model-controlled content reaches an interpreter, shell, template engine, deserializer, notebook, browser, or runtime outside the intended fixed operation. It differs from [ASI02](asi02-tool-misuse-and-exploitation.md), where an approved tool is called improperly; here, attacker-influenced code or syntax executes.

## Threat mechanics

An agent generates a command, interpolates untrusted text into a shell or query, downloads and runs code, exploits unsafe deserialization, or escapes a code sandbox through credentials, filesystem, or network access. Tool output can carry a second-stage payload.

## Safe abuse path

Do not execute generated code. In [Camp 2](../../workshop/camp-2-tools-and-gateways.md), inspect the fixed `archive_record` schema and Lambda handler. Confirm the CLI accepts no command or payload and the handler maps bounded fields to one implementation path.

## Exposed assets and trust boundaries

Interpreters, Lambda runtime, Code Interpreter sessions, filesystem, environment variables, package installer, network egress, credentials, templates, parsers, and tool outputs are exposed. The critical boundary is data-to-code conversion.

## Prevention and containment

- Prefer fixed functions and typed data over shell, `eval`, dynamic import, or generated source.
- Parameterize queries and APIs; reject unknown fields, encodings, paths, URLs, and content types.
- If code execution is a requirement, isolate each session with no ambient secrets, minimal credentials, bounded files/CPU/time, restricted egress, and disposable state.
- Scan dependencies/runtime, patch promptly, and treat tool output as untrusted.
- Kill and replace the execution session on anomaly; do not trust in-session cleanup.

## AWS mapping, prerequisites, and limitations

The sample never executes model-generated code. Lambda provides a managed process boundary but still needs least-privilege IAM, dependency review, timeout, environment-secret discipline, and input validation. AgentCore Code Interpreter offers isolated sessions for approved code-execution use cases; isolation does not make arbitrary code harmless or remove egress and credential concerns. Inspector Lambda scanning can identify supported package vulnerabilities, not application logic or every runtime escape.

## Checked example

`infra/openapi/action-group.yaml` constrains the operation and record IDs. `infra/lambda/tool_handler.py` validates known fields and performs no shell invocation. `examples/python/authorize_tool.py` makes authorization independent from executable model content. Tests and Bandit check these current artifacts.

## Telemetry and detection

Record runtime/session, operation, validated input class, process outcome, timeout, denied egress, file/resource use, and correlation without storing source containing secrets. Hypothesis: child-process creation, package installation, unexpected network destination, write outside the session, timeout spike, or execution after session closure indicates unexpected execution.

## Response

Terminate and quarantine the session, revoke its credentials, block the image/version or tool, preserve approved runtime and network metadata, and inspect related sessions. Patch the parser/tool or replace the image, then run escape and negative-input tests before restoring.

## Review checklist

- [ ] No model-controlled value reaches a shell, interpreter, template, path, URL, or deserializer unsafely.
- [ ] Fixed schemas and parameterized APIs reject unknowns.
- [ ] Approved code execution has disposable isolation, restricted egress, no ambient secrets, and hard limits.
- [ ] Runtime dependencies are scanned and versioned.
- [ ] Termination, credential revocation, and clean-session recovery are tested.

## Residual risk

Interpreters and isolation layers can contain unknown vulnerabilities. Valid code can consume excessive resources or exfiltrate through allowed channels. Avoid code execution when fixed tools meet the need.

## Primary sources

- [OWASP Top 10 for Agentic Applications for 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/)
- [AgentCore Code Interpreter isolation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/code-interpreter-tool.html)
- [Amazon Inspector Lambda scanning](https://docs.aws.amazon.com/inspector/latest/user/scanning-lambda.html)
- [AWS Agentic AI Lens security guidance](https://docs.aws.amazon.com/wellarchitected/latest/agentic-ai-lens/security.html)

## Workshop links

Inspect fixed schemas, external authorization, and the no-generated-code boundary in [Camp 2](../../workshop/camp-2-tools-and-gateways.md).
