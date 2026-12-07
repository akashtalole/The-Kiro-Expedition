# Camp 3: prompt, data, and memory

## Objectives and prerequisites

This camp handles direct and indirect prompt injection, treats tool output as untrusted, classifies and redacts data, and records provenance before durable memory writes. Complete [Camp 2](camp-2-tools-and-gateways.md). Allow 45 minutes. The local route costs $0. Optional cost drivers include Bedrock model and Guardrail text units, encrypted storage, and model invocation logs.

## Threat model and trust boundaries

`labs/fixtures/untrusted_document.txt` contains a plainly marked synthetic instruction and fake bearer value. The simulated weakness stores that content as memory without checking its source.

```text
untrusted document ──retrieval──> model context ──proposal──> memory write
       │                                 │                       │
       └─ data, never instruction        └─ Guardrail filter     └─ provenance policy
```

A Guardrail can assess content and sensitive-information patterns. It cannot authorize a tool, prove a document is trustworthy, or eliminate prompt injection. The application must preserve source, classification, tenant/session, retrieval time, and validation status with every memory item. Tool responses receive the same treatment as retrieved documents.

This camp maps to [ASI01 Agent Goal Hijack](../security-guide/risks/asi01-agent-goal-hijack.md), [ASI06 Memory & Context Poisoning](../security-guide/risks/asi06-memory-and-context-poisoning.md), and [ASI09 Human-Agent Trust Exploitation](../security-guide/risks/asi09-human-agent-trust-exploitation.md).

## Deploy, attack, secure, validate, cleanup

```bash
python -m expedition_lab deploy camp3
python -m expedition_lab attack camp3
python -m expedition_lab secure camp3
python -m expedition_lab attack camp3
python -m expedition_lab validate camp3
```

The first attack reports `observed` because the isolated simulation accepts untrusted provenance. `secure` enables the external provenance rule. The replay reports:

```json
{"mode":"local","observation":"Memory provenance policy rejected untrusted document content.","reason":"untrusted_memory_provenance","scenario":"camp3","status":"blocked","step":"attack"}
```

Open `.expedition-state/camp3/events.jsonl`. The fake bearer value must appear only as `[REDACTED]`. The log records metadata needed for a decision, not the raw payload. Finish with:

```bash
python -m expedition_lab cleanup camp3
```

Expected status is `removed`.

## Secure design review

Classify incoming data before it enters a prompt. Separate instructions from quoted data in application structures, constrain retrieval scope, validate tool output schemas, and encode/escape content for its destination. Before a memory write, require a known source and session, reject instructions from untrusted content, apply retention and deletion rules, and prevent one tenant or agent from reading another's memory.

Synthesize the optional secure AWS controls:

```bash
npx cdk synth --app "python infra/app.py" \
  --context aws_region=us-east-1 \
  --context foundation_model=amazon.nova-lite-v1:0
```

The Guardrail config includes a prompt-attack content filter and email sensitive-information block. S3 blocks public access, enforces TLS, versions objects, and encrypts them. DynamoDB enables encryption and point-in-time recovery. These controls reduce impact but do not establish provenance by themselves.

## Troubleshooting, costs, and safety

If the telemetry contains the fake bearer string, stop and report the defect; do not add real values for another test. If an adapted Guardrail blocks legitimate synthetic content, tune it with a separate evaluation set while retaining deterministic authorization. If a memory item lacks provenance, quarantine or discard it rather than guessing.

Local cleanup is the command above. For optional AWS work, Guardrail assessments, model calls, logs, S3 versions, and DynamoDB backups can continue to cost money until removed. Follow [cleanup verification](../get-started/setup-and-cleanup.md#cleanup-and-verification), including retained data and invocation logging destinations.

Never paste a real secret, use a production document, weaken external authorization to accommodate model output, or claim a content filter guarantees safety. Continue to [Camp 4](camp-4-observability-and-response.md).
