# Setup and cleanup

These steps set up the documentation and checks without AWS credentials. Run commands from the repository root.

## Local setup

Create and activate a virtual environment using your platform's supported method, then install bounded dependencies and the locked CDK CLI:

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev,site,infra]"
npm ci
```

Validate the foundation:

```bash
python -m pytest -q tests/test_docs_checks.py
mkdocs build --strict
python scripts/check_nav.py
python scripts/check_docs.py
```

For local authoring only, run `mkdocs serve` and open the URL it prints. Stop the server before cleanup. CI and release verification always use `mkdocs build --strict`, not the development server.

## Identity check before optional live mode

A later workshop feature will provide the live-mode command. Before using it, obtain temporary sandbox credentials and verify the identity and default Region:

```bash
aws sts get-caller-identity
aws configure get region
```

The expected Region is `us-east-1`. Do not proceed unless the account, role, and Region match the written workshop authorization. A live command must name the expected account and Region; cleanup must also include its separate destructive confirmation. The workshop will never require enabling an insecure cloud configuration.

## Cleanup and verification

For documentation-only work, remove generated output and the virtual environment through your platform's normal file-management process. The generated paths are `site/`, `.pytest_cache/`, `.ruff_cache/`, `node_modules/`, and the virtual environment directory you created. They are ignored by Git.

After a later local lab, use its scoped cleanup command so it removes only `.expedition-state/`. After an optional AWS lab, use the workshop's explicit live cleanup command with the same account and Region acknowledgement and its separate destruction confirmation. Do not substitute a broad account cleanup command.

Verify all of the following:

- The workshop CloudFormation stack no longer exists.
- Tagged workshop S3 objects and buckets, DynamoDB tables, Lambda functions, IAM roles, log groups, Bedrock agents, and guardrails are absent.
- No model invocation logging destination or workshop policy remains enabled unintentionally.
- Billing and CloudTrail show no continuing workshop activity.
- `git status --short` lists no generated output or synthetic local state.

If stack deletion fails, inspect the CloudFormation event, remove only the named retained workshop resource after checking its contents, then retry cleanup. Escalate unexpected resources instead of deleting them.
