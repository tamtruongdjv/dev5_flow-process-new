#!/usr/bin/env python3
"""Smoke test cho apply_rich_text.py — chỉ test phần logic thuần (không gọi Google API)."""
from __future__ import annotations

import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

import apply_rich_text as art  # noqa: E402


def test_no_bold_returns_plain_text() -> None:
    text, runs = art.parse_bold_markdown("Câu không có bold gì cả.")
    assert text == "Câu không có bold gì cả."
    assert runs == [{"startIndex": 0, "format": {"bold": False}}]


def test_single_bold_span() -> None:
    text, runs = art.parse_bold_markdown("Trước **Workform Fulltime** sau")
    assert text == "Trước Workform Fulltime sau"
    assert "**" not in text
    bold_start = text.index("Workform Fulltime")
    bold_end = bold_start + len("Workform Fulltime")
    starts = {r["startIndex"]: r["format"]["bold"] for r in runs}
    assert starts.get(bold_start) is True, runs
    assert starts.get(bold_end) is False, runs


def test_two_bold_sections_matches_real_ticket_example() -> None:
    raw = (
        "Giờ ưu tiên ban ngày request theo data working.\n\n"
        "**Workform Fulltime**\n"
        "Giờ ưu tiên ban ngày request theo data working.\n\n"
        "**Workform khác Fulltime**\n"
        "Mô tả tiếp theo."
    )
    text, runs = art.parse_bold_markdown(raw)
    assert "**" not in text
    assert text.count("Workform Fulltime") == 1
    assert text.count("Workform khác Fulltime") == 1
    bold_runs_on = [r for r in runs if r["format"]["bold"]]
    assert len(bold_runs_on) == 2, f"Kỳ vọng đúng 2 đoạn bold, có {len(bold_runs_on)}: {runs}"


def test_parse_a1_range() -> None:
    sheet, row, col = art.parse_a1_range("Sheet Name!B12")
    assert sheet == "Sheet Name"
    assert row == 11
    assert col == 1  # B -> index 1


def test_parse_a1_range_rejects_multi_cell() -> None:
    try:
        art.parse_a1_range("Sheet!A1:B2")
    except ValueError:
        pass
    else:
        raise AssertionError("Phải raise ValueError cho range nhiều cell")


def test_dry_run_exits_zero_without_calling_google_api() -> None:
    rc = art.main(["fake-spreadsheet-id", "--range", "Sheet1!A1", "--text", "x **y** z", "--dry-run"])
    assert rc == 0, "--dry-run phải luôn exit 0, không gọi Google API nên không cần credentials thật"


def run_all() -> int:
    tests = [
        test_no_bold_returns_plain_text,
        test_single_bold_span,
        test_two_bold_sections_matches_real_ticket_example,
        test_parse_a1_range,
        test_parse_a1_range_rejects_multi_cell,
        test_dry_run_exits_zero_without_calling_google_api,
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
