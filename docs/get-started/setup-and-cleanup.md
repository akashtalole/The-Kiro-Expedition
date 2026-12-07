# Setup and cleanup

These steps set up the documentation and checks without AWS credentials. Run commands from the repository root.

## Local setup

Create and activate a virtual environment using your platform's supported method, then install bounded dependencies and the locked CDK CLI:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev,site,infra]"
npm ci
```

Validate the project:

```bash
python -m pytest -q
npx cdk synth --app "python infra/app.py" \
  --context aws_region=us-east-1 \
  --context foundation_model=amazon.nova-lite-v1:0
mkdocs build --strict
python scripts/check_nav.py
python scripts/check_docs.py
```

Run the local lab lifecycle with `python -m expedition_lab`. For example:

```bash
python -m expedition_lab deploy base-camp
python -m expedition_lab attack base-camp
python -m expedition_lab secure base-camp
python -m expedition_lab attack base-camp
python -m expedition_lab validate base-camp
python -m expedition_lab cleanup base-camp
```

For local authoring only, run `mkdocs serve` and open the URL it prints. Stop the server before cleanup. CI and release verification always use `mkdocs build --strict`, not the development server.

## Identity check before optional live mode

The local workshop does not need AWS credentials. Before any separately approved live deployment, obtain temporary sandbox credentials and verify the identity and default Region:

```bash
aws sts get-caller-identity
aws configure get region
```

The expected Region is `us-east-1`. Do not proceed unless the account, role, and Region match the written workshop authorization. A CLI live request must include `--live`, `--account`, `--region`, and an exact `--acknowledge ACCOUNT:REGION`. Cleanup also requires `--confirm-destroy destroy:ACCOUNT:REGION`. The CLI verifies scope but does not invoke CDK; an authorized facilitator remains responsible for reviewing and running any deployment or destruction. The workshop never enables an insecure cloud configuration.

## Cleanup and verification

For documentation-only work, remove generated output and the virtual environment through your platform's normal file-management process. The generated paths are `site/`, `.pytest_cache/`, `.ruff_cache/`, `node_modules/`, and the virtual environment directory you created. They are ignored by Git.

After a local lab, run `python -m expedition_lab cleanup SCENARIO` so it removes only that scenario beneath `.expedition-state/`. After an optional AWS lab, first use the workshop's explicit live cleanup request with the same account and Region acknowledgement and its separate destruction confirmation, then have the authorized facilitator run the reviewed scoped CDK destroy. Do not substitute a broad account cleanup command.

Verify all of the following:

- The workshop CloudFormation stack no longer exists.
- Tagged workshop S3 objects and buckets, DynamoDB tables, Lambda functions, IAM roles, log groups, Bedrock agents, and guardrails are absent.
- No model invocation logging destination or workshop policy remains enabled unintentionally.
- Billing and CloudTrail show no continuing workshop activity.
- `git status --short` lists no generated output or synthetic local state.

If stack deletion fails, inspect the CloudFormation event, remove only the named retained workshop resource after checking its contents, then retry cleanup. Escalate unexpected resources instead of deleting them.
