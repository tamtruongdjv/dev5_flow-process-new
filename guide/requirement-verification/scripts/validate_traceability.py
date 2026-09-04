#!/usr/bin/env python3
"""Validate REQ traceability matrix markdown.
Usage: python validate_traceability.py verification.md
Exit 0 OK; 1 errors; 2 file missing."""
import argparse, re, sys
from pathlib import Path

EV = re.compile(r"\.(?:java|proto):\d+|#\w+|Test#|verify-only", re.I)
STATUS_OK = re.compile(r"✅|covered|⚠️|partial|❌|gap|⏸|blocked", re.I)

def parse_matrix(text):
    h, rows = [], []
    for line in text.splitlines():
        if not line.strip().startswith("|"): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and all(re.match(r"^[-:]+$", c.replace(" ", "")) for c in cells): continue
        if not h:
            h = [c.lower().replace(" ", "_") for c in cells]; continue
        rows.append(cells)
    return h, rows

def main():
    p = argparse.ArgumentParser()
    p.add_argument("file", type=Path)
    a = p.parse_args()
    if not a.file.is_file():
        print("ERROR: not found", file=sys.stderr); return 2
    h, rows = parse_matrix(a.file.read_text(encoding="utf-8"))
    if not h or not rows:
        print("ERROR: no matrix table", file=sys.stderr); return 1
    if "req" not in h or "status" not in h:
        print("ERROR: need req + status columns", file=sys.stderr); return 1
    si, ci = h.index("status"), h.index("code_evidence") if "code_evidence" in h else -1
    errs = []
    for i, row in enumerate(rows, 1):
        if len(row) <= si:
            errs.append(f"row {i}: incomplete"); continue
        if not STATUS_OK.search(row[si]):
            errs.append(f"row {i}: bad status '{row[si]}'")
        st = row[si].lower()
        if "covered" in st or "✅" in row[si]:
            row_txt = " | ".join(row)
            has_code = ci >= 0 and row[ci].strip() not in ("", "—", "-", "–")
            if not has_code and "verify-only" not in row_txt.lower() and not EV.search(row_txt):
                errs.append(f"row {i}: Covered without evidence cite")
    if errs:
        for e in errs: print(f"ERROR: {e}", file=sys.stderr)
        return 1
    print(f"OK: {len(rows)} rows validated"); return 0
if __name__ == "__main__": sys.exit(main())
