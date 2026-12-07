# Glossary

**Agent**
: A system in which a model can plan or select actions and interact with tools, memory, data, or other agents within defined boundaries.

**Amazon Bedrock AgentCore**
: AWS services for building and operating agents. Guide pages identify which AgentCore capabilities are optional and which sample controls are implemented locally.

**Deterministic authorization**
: A policy decision made by code or a policy engine from authenticated identity, action, resource, and context. Prompt text cannot grant this permission.

**Guardrail**
: A content assessment or filtering control around model input and output. A guardrail does not authorize tools and cannot eliminate prompt injection.

**Local simulation**
: The repository's isolated, synthetic environment for observing intentionally unsafe decisions without cloud resources or external targets.

**OWASP ASI01–ASI10**
: The identifiers for the OWASP Top 10 for Agentic Applications for 2026. See the [source register](sources.md).

**Provenance**
: Evidence of where data, memory, a message, or a tool result originated and how it changed.

**Sandbox account**
: A non-production AWS account isolated for authorized learning, with temporary credentials, cost controls, and no real data.

**Tool**
: A bounded capability an agent can request, such as reading a synthetic record or submitting an approved action. Tool schemas validate shape; authorization separately decides permission.

**Trust boundary**
: A point where data or control crosses between principals, privilege levels, systems, or validation assumptions.
