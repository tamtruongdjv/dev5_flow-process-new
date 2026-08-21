#!/usr/bin/env python3
"""Smoke tests for validate_spec.py — run: python scripts/test_validate_spec.py"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_spec import validate  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures"


def main() -> int:
    good_e, good_w = validate(FIX / "good_spec.md")
    bad_e, _ = validate(FIX / "bad_spec.md")

    ok = True
    if good_e:
        print("FAIL: good_spec should have 0 errors:", good_e)
        ok = False
    else:
        print("OK: good_spec PASS (errors=0)", f"warnings={len(good_w)}")

    if not bad_e:
        print("FAIL: bad_spec should have errors")
        ok = False
    else:
        print("OK: bad_spec caught", len(bad_e), "errors")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
