#!/usr/bin/env python3
"""Verify parallel Reader Edition chapter bookmarks and internal links."""
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "de", "tet")
LINK = re.compile(r"!?\[[^\]\n]+\]\(([^)\s]+)\)")
ANCHOR = re.compile(r'<a name="(chapter-\d\d)"></a>')


def main():
    errors = []
    expected = [f"chapter-{n:02d}" for n in range(1, 22)]
    for lang in LANGS:
        path = ROOT / "handbooks" / f"{lang}.md"
        if not path.is_file() or ANCHOR.findall(path.read_text(encoding="utf-8")) != expected:
            errors.append(f"{lang}: invalid chapter bookmarks")
    links = 0
    for path in ROOT.rglob("*.md"):
        fenced = False
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                fenced = not fenced
                continue
            if fenced:
                continue
            for match in LINK.finditer(line):
                link = match.group(1)
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                target = (path.parent / unquote(url.path)).resolve() if url.path else path
                links += 1
                if not target.is_file() or not target.is_relative_to(ROOT):
                    errors.append(f"{path.relative_to(ROOT)}: invalid {link}")
                elif url.fragment.startswith("chapter-") and url.fragment not in ANCHOR.findall(target.read_text(encoding="utf-8")):
                    errors.append(f"{path.relative_to(ROOT)}: missing bookmark {link}")
        if fenced:
            errors.append(f"{path.relative_to(ROOT)}: unclosed code block")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: three 21-chapter handbooks, {links} local links")


if __name__ == "__main__":
    main()
