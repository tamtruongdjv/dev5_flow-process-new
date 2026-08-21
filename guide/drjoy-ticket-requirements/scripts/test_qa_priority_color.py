#!/usr/bin/env python3
"""Test logic to mau Priority tab Q&A + chon dung ten tab — khong goi Google API."""
from __future__ import annotations

import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from color_qa_priority import build_priority_color_requests, find_qa_sheet_name  # noqa: E402
from sync_req_to_sheet import RED  # noqa: E402

fails: list[str] = []


def check(cond: bool, label: str) -> None:
    print(f"{'OK  ' if cond else 'FAIL'}: {label}")
    if not cond:
        fails.append(label)


# ---------------------------------------------------------------- find_qa_sheet_name
check(
    find_qa_sheet_name(["0.DoD", "1.REQ", "2.Q&A", "3.DEV"]) == "2.Q&A",
    "template gop -> chon dung tab 2.Q&A",
)
check(
    find_qa_sheet_name(["1.REQ", "2b.Q&A (JP⇄VN)", "2a.Q&A (VN⇄VN)"]) == "2b.Q&A (JP⇄VN)",
    "template tach -> chon dung tab 2b, khong nham sang 2a",
)
check(
    find_qa_sheet_name(["1.REQ", "2b"]) == "2b",
    "ten tab ngan '2b' van nhan dung",
)
try:
    find_qa_sheet_name(["1.REQ", "3.DEV"])
    check(False, "khong co tab Q&A nao -> phai raise ValueError")
except ValueError:
    check(True, "khong co tab Q&A nao -> raise ValueError dung")

# ---------------------------------------------------------------- build_priority_color_requests
reqs = build_priority_color_requests(sheet_id=123, priorities=["High", "High", "Normal", "", "Low"], start_row=2)
check(len(reqs) == 4, "bo qua o rong, chi tao request cho 4 o co gia tri")

high_reqs = [r for r in reqs if r["repeatCell"]["cell"]["userEnteredFormat"]["textFormat"].get("foregroundColor") == RED]
check(len(high_reqs) == 2, "dung 2 request to do cho 2 o High")

normal_reqs = [
    r
    for r in reqs
    if "foregroundColor" not in r["repeatCell"]["cell"]["userEnteredFormat"]["textFormat"]
]
check(len(normal_reqs) == 2, "Normal/Low -> khong set foregroundColor (reset ve mac dinh den)")

first = reqs[0]["repeatCell"]["range"]
check(
    first["startColumnIndex"] == 2 and first["endColumnIndex"] == 3,
    "dung cot C (index 2) cho Priority",
)
check(
    first["startRowIndex"] == 2 and first["endRowIndex"] == 3,
    "hang dau tien dung startRowIndex=2 (row 3 tren Sheet, 0-indexed)",
)

second = reqs[1]["repeatCell"]["range"]
check(second["startRowIndex"] == 3, "hang thu 2 dich xuong dung 1 (bo qua o rong o giua khong lam sai lech)")

third_row_idx_after_skip = reqs[2]["repeatCell"]["range"]["startRowIndex"]
check(
    third_row_idx_after_skip == 4,
    "Normal o vi tri thu 3 -> startRowIndex=4, dung du o rong (index 3) bi bo qua truoc do",
)

fields = reqs[0]["repeatCell"]["fields"]
check(
    fields == "userEnteredFormat.textFormat.foregroundColor",
    "field mask CHI foregroundColor — khong dam bold/font/align BA da set san tren template",
)

print()
if fails:
    print(f"{len(fails)} FAIL:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("Tat ca PASS")
