from pathlib import Path

import yaml

from scripts.check_docs import check_docs
from scripts.check_nav import check_navigation


def _site(tmp_path: Path, nav: list[object], pages: dict[str, str]) -> Path:
    docs = tmp_path / "docs"
    for relative_path, content in pages.items():
        path = docs / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    config = tmp_path / "mkdocs.yml"
    config.write_text(yaml.safe_dump({"docs_dir": "docs", "nav": nav}), encoding="utf-8")
    return config


def test_valid_navigation_and_links_pass(tmp_path: Path) -> None:
    config = _site(
        tmp_path,
        [{"Home": "index.md"}, {"Guide": [{"Start": "guide/start.md"}]}],
        {
            "index.md": "# Home\n\nRead the [start guide](guide/start.md#first-step).\n",
            "guide/start.md": "# Start\n\n## First step\n\nReturn [home](../index.md).\n",
        },
    )

    assert check_navigation(config) == []
    assert check_docs(tmp_path / "docs") == []


def test_navigation_rejects_missing_page(tmp_path: Path) -> None:
    config = _site(tmp_path, [{"Missing": "missing.md"}], {})

    assert "nav page does not exist: missing.md" in check_navigation(config)


def test_navigation_rejects_duplicate_and_unlisted_pages(tmp_path: Path) -> None:
    config = _site(
        tmp_path,
        [{"Home": "index.md"}, {"Home again": "index.md"}],
        {"index.md": "# Home\n", "extra.md": "# Extra\n"},
    )

    errors = check_navigation(config)
    assert "duplicate nav page: index.md (2 entries)" in errors
    assert "page is not listed in nav: extra.md" in errors


def test_docs_reject_missing_target(tmp_path: Path) -> None:
    _site(tmp_path, [{"Home": "index.md"}], {"index.md": "# Home\n\n[Lost](lost.md)\n"})

    assert check_docs(tmp_path / "docs") == ["index.md: missing target for lost.md"]


def test_docs_reject_missing_anchor(tmp_path: Path) -> None:
    _site(
        tmp_path,
        [{"Home": "index.md"}, {"Guide": "guide.md"}],
        {"index.md": "# Home\n\n[Wrong](guide.md#absent)\n", "guide.md": "# Guide\n"},
    )

    assert check_docs(tmp_path / "docs") == ["index.md: missing anchor #absent in guide.md#absent"]
