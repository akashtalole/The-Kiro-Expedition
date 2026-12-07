# Cost and safety

The local simulation and documentation build are the default and do not call AWS. Live work is optional and must be explicitly enabled by a later lab command.

## Non-negotiable safety rules

- Use only an authorized sandbox account, never production.
- Use IAM federation or temporary credentials and least privilege. Do not create or paste long-lived access keys.
- Use only synthetic data supplied by this repository.
- Never expose a vulnerable agent, tool, bucket, function, or endpoint publicly.
- Never run a live attack. Live validation may confirm that a secure control denies an inert test action.
- Require an explicit live flag plus account and Region acknowledgement. Require a separate confirmation for destructive cleanup.
- Stop if the account, role, Region, target, or expected resource tags do not match the approved scope.

## Cost controls

Before an optional deployment:

1. Check current prices for [Amazon Bedrock](https://aws.amazon.com/bedrock/pricing/), [AWS Lambda](https://aws.amazon.com/lambda/pricing/), [Amazon CloudWatch](https://aws.amazon.com/cloudwatch/pricing/), and storage services used by the stack.
2. Confirm model and service availability in `us-east-1`, or document an approved alternative Region.
3. Create an [AWS Budget](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html) and billing alert. A budget alerts; it does not automatically stop all spend.
4. Use low quotas, bounded log retention, request limits, and the smallest suitable model for the exercise.
5. Record deployment time and complete [cleanup verification](setup-and-cleanup.md#cleanup-and-verification) immediately after the session.

Cost depends on the selected model, token volume, tool calls, logs, retained data, Region, and session duration. This site does not provide a fixed estimate because AWS pricing and model availability change. Review the linked pricing pages on the day of the workshop.

## Data handling

Logs and traces can capture prompts, responses, tool arguments, and retrieved content. Configure redaction before collection, restrict log readers, set retention deliberately, and avoid logging credentials or raw sensitive payloads. Synthetic data remains subject to the same access and deletion discipline so the lab models sound operations.

## Incident stop condition

Stop the lab, disable further actions, preserve redacted evidence, and notify the account owner if a real secret, unexpected principal, production identifier, or unauthorized target appears. Do not continue to test the unexpected system.
