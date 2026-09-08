#!/usr/bin/env python3
"""Validate test matrix markdown. Usage: python validate_test_matrix.py matrix.md"""
import argparse, re, sys
from pathlib import Path
REQ = {"id", "req", "scenario", "type", "status"}

def parse_table(text):
    rows, headers = [], []
    for line in text.splitlines():
        if not line.strip().startswith("|"): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if cells and all(re.match(r"^[-:]+$", c.replace(" ", "")) for c in cells): continue
        if not headers: headers = [c.lower() for c in cells]; continue
        rows.append(cells)
    return headers, rows

def main():
    p = argparse.ArgumentParser()
    p.add_argument("matrix_file", type=Path)
    a = p.parse_args()
    if not a.matrix_file.is_file():
        print("ERROR: not found", file=sys.stderr); return 1
    h, rows = parse_table(a.matrix_file.read_text(encoding="utf-8"))
    if not h or REQ - set(h):
        print("ERROR: bad headers", file=sys.stderr); return 1
    if not rows:
        print("ERROR: no rows", file=sys.stderr); return 1
    print(f"OK: {len(rows)} rows"); return 0
if __name__ == "__main__": sys.exit(main())
