#!/usr/bin/env python3
"""Chạy toàn bộ smoke test của skill này trong 1 lệnh — tổng hợp kết quả từ 4 file test_*.py.

Dùng khi sửa bất kỳ script trong `scripts/` (rules_loader, validate_translation_snapshot,
diacritics_check, validate_format_snapshot, apply_rich_text) — chạy 1 lệnh thay vì gọi từng file:

    python scripts/run_all_tests.py
"""
from __future__ import annotations

import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

import test_validate_translation_snapshot as t1  # noqa: E402
import test_diacritics_check as t2  # noqa: E402
import test_validate_format_snapshot as t3  # noqa: E402
import test_apply_rich_text as t4  # noqa: E402

SUITES = [
    ("validate_translation_snapshot", t1),
    ("diacritics_check", t2),
    ("validate_format_snapshot", t3),
    ("apply_rich_text", t4),
]


def main() -> int:
    total_fail = 0
    for name, module in SUITES:
        print(f"\n===== {name} =====")
        rc = module.run_all()
        if rc != 0:
            total_fail += 1
    print("\n===== TỔNG KẾT =====")
    if total_fail:
        print(f"[FAIL] {total_fail}/{len(SUITES)} bộ test có lỗi — xem chi tiết ở trên.")
        return 1
    print(f"[PASS] Cả {len(SUITES)} bộ test đều PASS.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
