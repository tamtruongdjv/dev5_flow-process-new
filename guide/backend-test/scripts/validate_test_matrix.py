#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate test matrix markdown against backend-test template.

Usage:
    python validate_test_matrix.py cursor-docs/#257031-test-matrix.md

Required matrix columns (case-insensitive): ID, REQ, Scenario, Type.
Optional: Status, Test method (or Test method / Expected / Input summary).

Exit 0 if valid; 1 on validation errors; 2 on file/read errors.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_HEADERS = {"id", "req", "scenario", "type"}
VALID_TYPES = {
    "unit",
    "integration",
    "repository",
    "contract",
    "regression",
    "happy",
    "edge",
    "negative",
}
ID_PATTERN = re.compile(r"^T\d+$", re.IGNORECASE)


def parse_table(text: str) -> tuple[list[str], list[list[str]]]:
    """Return (normalized_headers, data_rows) from first markdown table in text."""
    headers: list[str] = []
    rows: list[list[str]] = []

    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if not cells:
            continue
        if all(re.match(r"^[-:]+$", c.replace(" ", "")) for c in cells):
            continue
        if not headers:
            headers = [c.lower() for c in cells]
            continue
        rows.append(cells)

    return headers, rows


def header_index(headers: list[str], name: str) -> int | None:
    name = name.lower()
    for i, h in enumerate(headers):
        if h == name or h.replace(" ", "") == name.replace(" ", ""):
            return i
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate backend-test matrix markdown")
    parser.add_argument("matrix_file", type=Path, help="Path to *-test-matrix.md")
    args = parser.parse_args()

    if not args.matrix_file.is_file():
        print(f"ERROR: file not found: {args.matrix_file}", file=sys.stderr)
        return 2

    text = args.matrix_file.read_text(encoding="utf-8")
    headers, rows = parse_table(text)

    if not headers:
        print("ERROR: no markdown table found", file=sys.stderr)
        return 1

    header_set = set(headers)
    missing = REQUIRED_HEADERS - header_set
    if missing:
        print(f"ERROR: missing required columns: {', '.join(sorted(missing))}", file=sys.stderr)
        print(f"       found: {', '.join(headers)}", file=sys.stderr)
        return 1

    if not rows:
        print("ERROR: matrix has headers but no data rows", file=sys.stderr)
        return 1

    id_idx = header_index(headers, "id")
    req_idx = header_index(headers, "req")
    type_idx = header_index(headers, "type")
    status_idx = header_index(headers, "status")

    assert id_idx is not None and req_idx is not None and type_idx is not None

    errors: list[str] = []
    warnings: list[str] = []
    seen_ids: set[str] = set()

    for line_no, row in enumerate(rows, start=1):
        if len(row) <= max(id_idx, req_idx, type_idx):
            errors.append(f"row {line_no}: not enough columns")
            continue

        test_id = row[id_idx].strip()
        req = row[req_idx].strip()
        test_type = row[type_idx].strip()

        if not test_id:
            errors.append(f"row {line_no}: empty ID")
        elif test_id.upper() in seen_ids:
            errors.append(f"row {line_no}: duplicate ID {test_id}")
        else:
            seen_ids.add(test_id.upper())
            if not ID_PATTERN.match(test_id):
                warnings.append(f"row {line_no}: ID '{test_id}' — prefer T1, T2, ...")

        if not req:
            errors.append(f"row {line_no}: empty REQ")

        if not test_type:
            errors.append(f"row {line_no}: empty Type")
        elif test_type.lower() not in VALID_TYPES:
            errors.append(
                f"row {line_no}: invalid Type '{test_type}' "
                f"(allowed: Unit, Integration, Repository, Contract, Regression, ...)"
            )

        if status_idx is not None and len(row) > status_idx:
            status = row[status_idx].strip().lower()
            if status and status not in {"pass", "fail", "blocked", "skip", "pending", "-", "\u2014"}:
                warnings.append(
                    f"row {line_no}: Status '{row[status_idx].strip()}' — use pass/fail/blocked/skip/pending"
                )

    for w in warnings:
        print(f"WARN: {w}", file=sys.stderr)

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(f"OK: {len(rows)} rows, IDs {', '.join(sorted(seen_ids, key=str.upper))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
