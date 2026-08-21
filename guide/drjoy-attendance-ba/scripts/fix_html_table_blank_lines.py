#!/usr/bin/env python3
"""Remove blank lines inside HTML <table> blocks.

CommonMark / VS Code Markdown Preview terminates HTML blocks on blank lines,
so rows after the first internal blank line render as plain text instead of table cells.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def strip_blank_lines_in_tables(content: str) -> str:
    pattern = re.compile(r"<table\b[^>]*>.*?</table>", re.DOTALL | re.IGNORECASE)

    def repl(match: re.Match[str]) -> str:
        block = match.group(0)
        lines = block.splitlines()
        kept = [line for line in lines if line.strip() != ""]
        return "\n".join(kept)

    return pattern.sub(repl, content)


def process(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    updated = strip_blank_lines_in_tables(original)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        print(f"  updated {path.name}")
        return True
    print(f"  skip {path.name}")
    return False


def main() -> int:
    if len(sys.argv) > 1:
        paths = [Path(p) for p in sys.argv[1:]]
    else:
        paths = sorted(Path("docs/specs").glob("at*.md"))
    for path in paths:
        process(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
