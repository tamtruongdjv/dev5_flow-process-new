#!/usr/bin/env python3
"""Test logic phan loai Q# da ap / can ap / can ra go — khong goi Google API."""
from __future__ import annotations

import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from qa_apply_tracker import (  # noqa: E402
    answer_fingerprint,
    classify_qa,
    find_qa_sheet_name,
    parse_qa_rows,
)

fails: list[str] = []


def check(cond: bool, label: str) -> None:
    print(f"{'OK  ' if cond else 'FAIL'}: {label}")
    if not cond:
        fails.append(label)


# ---------------------------------------------------------------- find_qa_sheet_name (dung lai pattern)
check(find_qa_sheet_name(["1.REQ", "2.Q&A"]) == "2.Q&A", "tab gop -> '2.Q&A'")
check(find_qa_sheet_name(["1.REQ", "2b.Q&A (JP⇄VN)"]) == "2b.Q&A (JP⇄VN)", "tab tach -> '2b'")

# ---------------------------------------------------------------- parse_qa_rows
raw = [
    ["1", "AT0073", "High", "", "", "Resolved", "", "hoi vn", "tra loi vn", "", "hoi jp", "tra loi jp", "X"],
    [],  # hang trong giua chung -> phai bo qua
    ["2", "AT0073", "Normal", "", "", "New", "", "hoi 2"],
    ["3", "AT0026", "High", "", "", "Rejected", "", "hoi 3", "", "", "hoi 3 jp"],
]
rows = parse_qa_rows(raw)
check(len(rows) == 3, "bo qua hang trong, giu dung 3 hang co du lieu")
check(rows[0]["num"] == "1" and rows[0]["status"] == "Resolved", "hang 1 doc dung num + status")
check(rows[0]["a_jp"] == "tra loi jp", "hang 1 doc dung cot 回答_JP (index 11)")
check(rows[1]["num"] == "2" and rows[1]["status"] == "New", "hang thieu cot sau van doc duoc, khong crash")
check(rows[1]["a_jp"] == "", "hang thieu cot -> field rong, khong loi index")

# ---------------------------------------------------------------- answer_fingerprint
h1 = answer_fingerprint("回答A", "answer A")
h2 = answer_fingerprint("回答A", "answer A")
h3 = answer_fingerprint("回答B", "answer A")
check(h1 == h2, "cung noi dung -> cung hash")
check(h1 != h3, "doi 回答_JP -> hash doi")
h4 = answer_fingerprint("回答A", "answer A (da sua VN)")
check(h1 != h4, "doi 回答_VN (dung 回答_JP) -> hash van doi (nhay ca 2 nguon)")

# ---------------------------------------------------------------- classify_qa
rows2 = [
    {"num": "1", "status": "Resolved", "a_jp": "tra loi 1", "a_vn": "", "screen_id": "AT0073", "priority": "High", "q_jp": "", "q_vn": ""},
    {"num": "2", "status": "Done", "a_jp": "tra loi 2", "a_vn": "", "screen_id": "AT0073", "priority": "High", "q_jp": "", "q_vn": ""},
    {"num": "3", "status": "New", "a_jp": "", "a_vn": "", "screen_id": "AT0073", "priority": "High", "q_jp": "", "q_vn": ""},
    {"num": "4", "status": "Doing", "a_jp": "", "a_vn": "", "screen_id": "AT0073", "priority": "High", "q_jp": "", "q_vn": ""},
    {"num": "5", "status": "Rejected", "a_jp": "", "a_vn": "", "screen_id": "AT0073", "priority": "High", "q_jp": "", "q_vn": ""},
    {"num": "6", "status": "Rejected", "a_jp": "", "a_vn": "", "screen_id": "AT0073", "priority": "High", "q_jp": "", "q_vn": ""},
]

# Q1 chua tung ap; Q2 da ap dung hash cu; Q6 tung ap roi nhung gio Rejected
applied_state = {
    "2": {"req_ids": ["1"], "answer_hash": answer_fingerprint("tra loi 2", ""), "applied_at": "2026-08-20"},
    "6": {"req_ids": ["1"], "answer_hash": answer_fingerprint("", ""), "applied_at": "2026-08-19"},
}
buckets = classify_qa(rows2, applied_state)

check([r["num"] for r in buckets["pending"]] == ["1"], "Q1 Resolved chua tung ap -> pending")
check([r["num"] for r in buckets["up_to_date"]] == ["2"], "Q2 Done, hash khop -> up_to_date, khong doc lai")
check(
    [r["num"] for r in buckets["not_actionable"]] == ["3", "4", "5"],
    "Q3 New, Q4 Doing, Q5 Rejected-chua-ap -> not_actionable",
)
check(
    [r["num"] for r in buckets["rejected_needs_review"]] == ["6"],
    "Q6 Rejected NHUNG da tung ap truoc do -> can ra go, khong duoc bo qua im lang",
)

# Cau tra loi Q2 bi sua lai sau khi da ap (Status van Done) -> phai quay lai pending
rows3 = [r.copy() for r in rows2]
rows3[1] = {**rows3[1], "a_jp": "tra loi 2 DA SUA LAI"}
buckets2 = classify_qa(rows3, applied_state)
check(
    [r["num"] for r in buckets2["pending"]] == ["1", "2"],
    "Q2 sua lai cau tra loi sau khi da ap -> quay lai pending, KHONG bi coi la up_to_date nham",
)

print()
if fails:
    print(f"{len(fails)} FAIL:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("Tat ca PASS")
