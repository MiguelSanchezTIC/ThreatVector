#!/usr/bin/env python3
"""Validate chapter parity, Markdown local links, and fenced code blocks offline."""
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "de", "tet")
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^)\s]+)\)")


def main():
    errors = []
    chapter_sets = {
        lang: {p.name for p in (ROOT / "docs" / lang).glob("[0-9][0-9]-*.md")}
        for lang in LANGS
    }
    reference = chapter_sets["en"]
    if not reference:
        errors.append("No English chapters found")
    for lang in LANGS:
        if chapter_sets[lang] != reference:
            errors.append(f"{lang}: chapter names differ from English")
        if not (ROOT / "docs" / lang / "README.md").is_file():
            errors.append(f"{lang}: missing index")
    numbers = sorted(int(name[:2]) for name in reference)
    if numbers != list(range(1, len(reference) + 1)):
        errors.append("Chapter numbers must be contiguous")
    files = sorted(ROOT.rglob("*.md"))
    count = 0
    for path in files:
        body = path.read_text(encoding="utf-8")
        fenced = False
        for line in body.splitlines():
            if line.startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in LINK.finditer(line):
                link = match.group(1)
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                count += 1
                target = (path.parent / unquote(url.path)).resolve()
                if not target.is_relative_to(ROOT) or not target.exists():
                    errors.append(f"{path.relative_to(ROOT)}: invalid local link {link}")
        if fenced:
            errors.append(f"{path.relative_to(ROOT)}: unclosed fenced code")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: {len(reference)} chapters × {len(LANGS)} languages, "
          f"{len(files)} Markdown files, {count} local links")


if __name__ == "__main__":
    main()
