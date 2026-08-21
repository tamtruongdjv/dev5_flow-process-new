#!/usr/bin/env python3
"""Extract embedded images from Google Docs HTML export (export_file base64 JSON)."""
from __future__ import annotations

import base64
import json
import re
import sys
from pathlib import Path

IMG_RE = re.compile(
    r'<img[^>]+src="(data:image/[^;]+;base64,[^"]+)"[^>]*>',
    re.IGNORECASE,
)
LABEL_RE = re.compile(r"\b(AT\d{4}(?:_[A-Za-z0-9]+)?)\b")


def load_html(export_json: Path) -> str:
    data = json.loads(export_json.read_text(encoding="utf-8"))
    raw = base64.b64decode(data["base64"])
    return raw.decode("utf-8", errors="replace")


def find_label_before(html: str, pos: int, window: int = 4000) -> str | None:
    chunk = html[max(0, pos - window) : pos]
    labels = LABEL_RE.findall(chunk)
    return labels[-1] if labels else None


def extract(export_json: Path, out_dir: Path, prefix: str | None = None) -> list[str]:
    html = load_html(export_json)
    out_dir.mkdir(parents=True, exist_ok=True)
    saved: list[str] = []
    seen: set[str] = set()

    for i, m in enumerate(IMG_RE.finditer(html)):
        src = m.group(1)
        header, b64 = src.split(",", 1)
        ext = "png" if "png" in header else "jpg"
        label = find_label_before(html, m.start()) or f"img_{i+1:02d}"
        if prefix and not label.startswith(prefix):
            if not label.startswith("AT"):
                label = f"{prefix}_{i+1:02d}"
            elif prefix[:6] not in label:
                continue
        name = label if label.endswith((".png", ".jpg")) else f"{label}.{ext}"
        if name in seen:
            name = f"{label}_{i+1:02d}.{ext}"
        seen.add(name)
        path = out_dir / name
        path.write_bytes(base64.b64decode(b64))
        saved.append(str(path))
        print(f"  saved {path.name}")

    return saved


def main() -> int:
    if len(sys.argv) < 3:
        print(
            "Usage: python scripts/extract_srs_images.py "
            "<export.json> <out_dir> [prefix e.g. AT0104]",
            file=sys.stderr,
        )
        return 1
    export_json = Path(sys.argv[1])
    out_dir = Path(sys.argv[2])
    prefix = sys.argv[3] if len(sys.argv) > 3 else None
    if not export_json.exists():
        print(f"Missing {export_json}", file=sys.stderr)
        return 1
    saved = extract(export_json, out_dir, prefix)
    print(f"Total: {len(saved)} images -> {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
