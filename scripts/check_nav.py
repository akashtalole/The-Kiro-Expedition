"""Require each Markdown page to appear exactly once in the MkDocs navigation."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
from typing import Any

import yaml


def _nav_paths(node: Any) -> list[str]:
    if isinstance(node, str):
        return [node] if node.endswith(".md") else []
    if isinstance(node, list):
        return [path for child in node for path in _nav_paths(child)]
    if isinstance(node, dict):
        return [path for child in node.values() for path in _nav_paths(child)]
    return []


def check_navigation(config_path: Path) -> list[str]:
    """Return navigation inventory errors for one MkDocs configuration."""
    config_path = config_path.resolve()
    config = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    docs_dir = (config_path.parent / config.get("docs_dir", "docs")).resolve()
    pages = {
        path.relative_to(docs_dir).as_posix()
        for path in docs_dir.rglob("*.md")
        if not any(part.startswith(".") for part in path.relative_to(docs_dir).parts)
    }
    nav_paths = _nav_paths(config.get("nav", []))
    counts = Counter(nav_paths)
    errors: list[str] = []

    for path, count in sorted(counts.items()):
        if count > 1:
            errors.append(f"duplicate nav page: {path} ({count} entries)")
        if path not in pages:
            errors.append(f"nav page does not exist: {path}")

    for path in sorted(pages - counts.keys()):
        errors.append(f"page is not listed in nav: {path}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", nargs="?", type=Path, default=Path("mkdocs.yml"))
    args = parser.parse_args()
    errors = check_navigation(args.config)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Navigation inventory is complete and unique.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
