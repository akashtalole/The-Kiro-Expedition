.PHONY: install docs test lint security synth check

install:
	python -m pip install -e ".[dev,site,infra]"
	npm ci

docs:
	mkdocs build --strict
	python scripts/check_nav.py
	python scripts/check_docs.py

test:
	python -m pytest -q

lint:
	python -m ruff check src labs infra examples scripts tests
	python -m ruff format --check src labs infra examples scripts tests

security:
	python -m bandit -q -r src infra examples scripts
	python -m pip_audit
	git -C /projects/sandbox/.worktrees/the-kiro-expedition-agentic-security ls-files -z | xargs -0 detect-secrets-hook --baseline .secrets.baseline
	git -C /projects/sandbox/.worktrees/the-kiro-expedition-agentic-security diff --exit-code -- .secrets.baseline

synth:
	@if test -f infra/app.py; then \
		npx cdk synth --app "python infra/app.py" --context aws_region=us-east-1 --context foundation_model=amazon.nova-lite-v1:0; \
	else \
		echo "CDK application will be added in the infrastructure feature."; \
	fi

check: lint test docs security synth
