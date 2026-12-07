# Contributing

Contributions should preserve the workshop's defensive scope, deterministic controls, and one-site structure.

## Development setup

1. Use Python 3.11 or newer, Node.js 20 or newer, and Git.
2. Create and activate a virtual environment.
3. Install the bounded Python extras and locked repository-local CDK CLI:

   ```bash
   python -m pip install -e ".[dev,site,infra]"
   npm ci
   ```

4. Make a focused change. Add every normal documentation page exactly once to `mkdocs.yml`.
5. Run the relevant tests, then run `make check` once the complete lab and infrastructure features are present.

For documentation-only changes, run:

```bash
python -m pytest -q tests/test_docs_checks.py
mkdocs build --strict
python scripts/check_nav.py
python scripts/check_docs.py
```

## Content and code rules

- Write original material and cite primary sources.
- Use synthetic examples. Do not commit credentials, customer data, model transcripts, or security findings.
- Keep insecure behavior inside the clearly marked local simulation. Cloud infrastructure must remain secure by default.
- Require deterministic authorization outside prompts for tool use and consequential actions.
- Do not add live attack instructions, public vulnerable endpoints, or automatic destructive commands.
- Keep dependency ranges bounded and update `package-lock.json` through npm.

Report suspected vulnerabilities privately as described in [SECURITY.md](SECURITY.md), not in a public issue.
