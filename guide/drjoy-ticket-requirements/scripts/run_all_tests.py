#!/usr/bin/env python3
"""Chạy toàn bộ smoke test của skill trong 1 lệnh.

    python scripts/run_all_tests.py

Không thay đổi quy trình Mode A/B — chỉ gom các `test_*.py` đã có.
Không gọi Google API / Redmine (toàn bộ suite là unit/smoke local).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

SCRIPTS = Path(__file__).resolve().parent

SUITES = [
    "test_validate_requirements.py",
    "test_validate_qa.py",
    "test_check_md_sheet_sync.py",
    "test_update_column.py",
    "test_sheet_formatting.py",
    "test_qa_priority_color.py",
    "test_qa_apply_tracker.py",
]


def main() -> int:
    failed = 0
    for name in SUITES:
        print(f"\n===== {name} =====", flush=True)
        rc = subprocess.call(
            [sys.executable, "-u", str(SCRIPTS / name)],
        )
        if rc != 0:
            failed += 1
    print("\n===== TỔNG KẾT =====", flush=True)
    if failed:
        print(f"[FAIL] {failed}/{len(SUITES)} bộ test có lỗi — xem chi tiết ở trên.", flush=True)
        return 1
    print(f"[PASS] Cả {len(SUITES)} bộ test đều PASS.", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
