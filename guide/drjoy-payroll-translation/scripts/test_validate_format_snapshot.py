#!/usr/bin/env python3
"""Smoke test cho validate_format_snapshot.py."""
from __future__ import annotations

import json
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate_format_snapshot as v  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def test_good_fixture_passes() -> None:
    rc = v.main([str(FIXTURES / "format_good.json")])
    assert rc == 0, "format_good.json phải PASS"


def test_bad_fixture_fails_and_lists_all_3_bug_classes() -> None:
    data = json.loads((FIXTURES / "format_bad.json").read_text(encoding="utf-8"))
    findings = v.run_checks(data)
    joined = "\n".join(findings)
    assert "CENTER" in joined, "Phải bắt được header không CENTER"
    assert "Comic Sans" in joined, "Phải bắt được font sai"
    assert "Summary" in joined, "Phải bắt được Summary bị trim nhầm"
    assert "Điều kiện chung" in joined, "Phải bắt được sheet dịch CHƯA trim"
    assert len(findings) >= 4, findings


def test_summary_not_flagged_when_left_untrimmed() -> None:
    data = {
        "cell_formats": [],
        "sheet_list": {"sheets": [{"properties": {"title": "Summary", "gridProperties": {"rowCount": 1000}}}]},
    }
    assert v.run_checks(data) == []


def test_translated_sheet_not_flagged_when_trimmed() -> None:
    data = {
        "cell_formats": [],
        "sheet_list": {"sheets": [{"properties": {"title": "Bảng pattern", "gridProperties": {"rowCount": 30}}}]},
    }
    assert v.run_checks(data) == []


def run_all() -> int:
    tests = [
        test_good_fixture_passes,
        test_bad_fixture_fails_and_lists_all_3_bug_classes,
        test_summary_not_flagged_when_left_untrimmed,
        test_translated_sheet_not_flagged_when_trimmed,
    ]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"[PASS] {t.__name__}")
        except AssertionError as e:
            failed += 1
            print(f"[FAIL] {t.__name__}: {e}")
    if failed:
        print(f"\n{failed}/{len(tests)} test FAIL")
        return 1
    print(f"\nAll {len(tests)} tests PASS")
    return 0


if __name__ == "__main__":
    sys.exit(run_all())
