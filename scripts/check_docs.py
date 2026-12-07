"""Check local Markdown links and heading anchors across the documentation tree."""

from __future__ import annotations

import argparse
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)
EXPLICIT_ID_RE = re.compile(r"\s*\{[^}]*#([A-Za-z][\w:.-]*)[^}]*\}\s*$")
HTML_ID_RE = re.compile(r"<(?:a|[^>]+)\b(?:id|name)=[\"']([^\"']+)[\"']", re.IGNORECASE)
SCHEME_RE = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def _slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[`*_~]", "", text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^\w\s-]", "", text.lower())
    return re.sub(r"[-\s]+", "-", text).strip("-")


def _anchors(markdown: str) -> set[str]:
    anchors = set(HTML_ID_RE.findall(markdown))
    seen: dict[str, int] = {}
    for heading in HEADING_RE.findall(markdown):
        explicit = EXPLICIT_ID_RE.search(heading)
        if explicit:
            anchors.add(explicit.group(1))
            continue
        base = _slug(heading)
        count = seen.get(base, 0)
        seen[base] = count + 1
        anchors.add(base if count == 0 else f"{base}_{count}")
    return anchors


def _resolve_target(source: Path, raw_path: str, docs_dir: Path) -> Path | None:
    if not raw_path:
        return source
    candidate = (source.parent / unquote(raw_path)).resolve()
    try:
        candidate.relative_to(docs_dir)
    except ValueError:
        return None
    if candidate.suffix.lower() == ".md":
        return candidate
    if candidate.suffix:
        return candidate if candidate.exists() else None
    markdown_candidate = candidate.with_suffix(".md")
    if markdown_candidate.exists():
        return markdown_candidate
    index_candidate = candidate / "index.md"
    return index_candidate if index_candidate.exists() else candidate


def check_docs(docs_dir: Path) -> list[str]:
    """Return errors for unresolved local links and fragments."""
    docs_dir = docs_dir.resolve()
    pages = sorted(docs_dir.rglob("*.md"))
    anchor_cache = {page: _anchors(page.read_text(encoding="utf-8")) for page in pages}
    errors: list[str] = []

    for source in pages:
        markdown = source.read_text(encoding="utf-8")
        for raw_link in LINK_RE.findall(markdown):
            link = raw_link.strip().split(maxsplit=1)[0].strip("<>")
            if not link or SCHEME_RE.match(link) or link.startswith("//"):
                continue
            parts = urlsplit(link)
            target = _resolve_target(source, parts.path, docs_dir)
            location = source.relative_to(docs_dir).as_posix()
            if target is None or not target.is_file():
                errors.append(f"{location}: missing target for {link}")
                continue
            if parts.fragment and target.suffix.lower() == ".md":
                fragment = unquote(parts.fragment)
                anchors = anchor_cache.get(target)
                if anchors is None:
                    anchors = _anchors(target.read_text(encoding="utf-8"))
                    anchor_cache[target] = anchors
                if fragment not in anchors:
                    errors.append(f"{location}: missing anchor #{fragment} in {link}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docs_dir", nargs="?", type=Path, default=Path("docs"))
    args = parser.parse_args()
    errors = check_docs(args.docs_dir)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("Internal documentation links and anchors resolve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
