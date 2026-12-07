# AWS control matrix

The mapping shows where a control can help. Availability, Region support, pricing, quotas, configuration, and workload fit must be checked before adoption.

| Security objective | Sample implementation | Optional AWS capability | Limitation / owner |
| --- | --- | --- | --- |
| Scoped workload identity | Separate scoped agent and Lambda roles | IAM roles and temporary credentials | Application must preserve end-user context; platform owns policy |
| Secret handling | No secret required or stored | Secrets Manager rotation and resource policies | Retrieval must remain scoped; application must not place values in prompts/logs |
| Tool authorization | Deterministic Python policy and checked Cedar example | AgentCore Policy/Gateway; IAM as outer boundary | IAM alone does not express all business arguments; application owns decision |
| Consequential action | OpenAPI confirmation flag | Bedrock Agents user confirmation and return control | Re-authorize current state after confirmation |
| Input/content screening | Guardrail prompt-attack and PII configuration | Bedrock Guardrails | Does not authorize tools or eliminate injection |
| Data protection | Private encrypted S3; encrypted PITR DynamoDB | KMS, S3, DynamoDB controls | Encryption does not establish provenance or tenant scope |
| Session/memory isolation | Local per-scenario state and provenance rule | AgentCore Runtime sessions and Memory controls | Validate tenant/session binding and deletion behavior |
| Code execution isolation | Sample forbids generated code | AgentCore Code Interpreter isolation; Lambda isolation; Inspector Lambda scanning | Sandbox escape and dependency risk remain; constrain egress and credentials |
| Observability | Redacted structured events | AgentCore observability, Bedrock traces/model logs, CloudWatch, CloudTrail | Model logs are opt-in and may contain sensitive content |
| Threat detection | Checked Logs Insights and CloudTrail Lake queries | GuardDuty AI Protection | Findings require configured coverage and response ownership |
| Cascade control | Request budget and emergency stop | Service quotas, concurrency, alarms | Quotas are not business-level authorization; platform/application share ownership |
| Supply chain | Locked dependencies and CI checks | Inspector Lambda scanning, artifact signing services | Models, prompts, plugins, and data also need provenance |

Review the [reference architecture](reference-architecture.md), then use the [detection cookbook](detection-and-response.md) to turn selected controls into operational evidence.
