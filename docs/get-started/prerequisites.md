# Prerequisites

Prepare a local development environment first. AWS credentials are not required for the local simulation, tests, documentation build, or credential-free CDK synthesis.

## Required local tools

| Tool | Requirement | Purpose |
| --- | --- | --- |
| Python | 3.11, 3.12, or 3.13 | Lab CLI, tests, checks, and AWS CDK application |
| Node.js | 20 or newer with npm | Locked repository-local AWS CDK v2 CLI |
| Git | Current supported release | Source control |
| Browser | Current supported release | Local and published MkDocs site |

The infrastructure code uses **AWS CDK v2 in Python**. Run it through `npx cdk` so the repository's locked CLI is used instead of an unrelated global installation.

## AWS sandbox for optional live work

Local work is the default. If a later camp explicitly offers live mode, prepare all of the following:

- A dedicated, non-production AWS account or isolated workshop sandbox you are authorized to use.
- IAM Identity Center, federation, or another source of **temporary credentials**. Do not create long-lived access keys for this workshop.
- A least-privilege role scoped to the workshop stack and its tagged resources.
- Access to Amazon Bedrock and the relevant agent services in the selected Region, subject to your organization's policies.
- A budget and billing alert appropriate for your account.
- Permission to inspect CloudFormation, CloudTrail, CloudWatch, IAM, Amazon S3, Amazon DynamoDB, AWS Lambda, and Amazon Bedrock resources created by the workshop.

The documented default Region is `us-east-1`. Model IDs, Amazon Bedrock features, Amazon Bedrock AgentCore features, quotas, and prices vary by Region and account. Confirm [Amazon Bedrock supported Regions and models](https://docs.aws.amazon.com/bedrock/latest/userguide/models-regions.html), service availability, quotas, and current pricing before any live action.

## Data and identity rules

Use only repository-provided synthetic records and inert test prompts. Do not paste production data, personal data, customer content, real credentials, proprietary prompts, or unredacted model transcripts into a lab.

Before live work, record the expected AWS account ID, role, and Region. Stop if the active identity differs. Read [Cost and safety](cost-and-safety.md) and [Setup and cleanup](setup-and-cleanup.md) before proceeding.
