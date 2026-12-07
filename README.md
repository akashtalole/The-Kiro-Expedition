# The Kiro Expedition

The Kiro Expedition is a defensive, hands-on AWS agentic AI security workshop and implementation guide. One MkDocs site combines progressive workshop camps with a role-based security guide grounded in the OWASP Top 10 for Agentic Applications for 2026 and primary AWS guidance.

## Start locally

Prerequisites: Python 3.11+, Node.js 20+, and Git. AWS access is not required to build the site or run the local documentation checks.

```bash
python -m pip install -e ".[dev,site,infra]"
npm ci
mkdocs serve
```

`mkdocs serve` is for local authoring. CI uses a strict, single-run build:

```bash
python -m pytest -q tests/test_docs_checks.py
mkdocs build --strict
python scripts/check_nav.py
python scripts/check_docs.py
```

The published site is configured for [GitHub Pages](https://akashtalole.github.io/The-Kiro-Expedition/). Start with the [prerequisites](docs/get-started/prerequisites.md) and [cost and safety rules](docs/get-started/cost-and-safety.md).

## Safety boundary

All workshop examples use synthetic data and local simulation by default. Never use production accounts, real secrets, personal data, or public vulnerable endpoints. Live AWS actions require an explicit opt-in and temporary sandbox credentials. The cloud architecture is secure by default; intentionally vulnerable behavior is confined to the marked local simulation.

See [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes and [SECURITY.md](SECURITY.md) for private vulnerability reporting.

## License

This project is available under the terms in [LICENSE](LICENSE).
