#!/usr/bin/env python3
"""Test logic so sanh .md vs Sheet — khong goi Google API."""
from __future__ import annotations

import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_md_sheet_sync import (  # noqa: E402
    _extract_hyperlink_target,
    diff_ref_rows,
    diff_req_descriptions,
)

fails: list[str] = []


def check(cond: bool, label: str) -> None:
    print(f"{'OK  ' if cond else 'FAIL'}: {label}")
    if not cond:
        fails.append(label)


# ---------------------------------------------------------------- diff_req_descriptions
md_rows = [
    {"id": "1", "desc_html": "<strong>AT0073</strong><br>Hiện tại"},
    {"id": "2", "desc_html": "<strong>AT0029</strong><br>Hiện tại"},
]
sheet_ok = ["AT0073\nHiện tại", "AT0029\nHiện tại"]
check(diff_req_descriptions(md_rows, sheet_ok) == [], "noi dung khop -> khong co mismatch")

sheet_stale = ["AT0073\nHiện tại.", "AT0029\nHiện tại"]  # Sheet con dau cham cu, .md da bo
mism = diff_req_descriptions(md_rows, sheet_stale)
check(len(mism) == 1 and "REQ#1" in mism[0], "phat hien dung REQ#1 lech (dung ca that da xay ra)")

sheet_short = ["AT0073\nHiện tại"]  # thieu 1 hang
mism2 = diff_req_descriptions(md_rows, sheet_short)
check(any("lech" in m.lower() for m in mism2), "phat hien so hang lech")

sheet_trailing_space = ["AT0073\nHiện tại  ", "AT0029\nHiện tại"]
check(diff_req_descriptions(md_rows, sheet_trailing_space) == [], "khoang trang thua cuoi khong tinh la lech")

# ---------------------------------------------------------------- diff_ref_rows
md_refs = [{"id": "1", "url": "https://redmine.famishare.jp/issues/262274"}]
sheet_refs_ok = [("https://redmine.famishare.jp/issues/262274", "Ticket #262274")]
check(diff_ref_rows(md_refs, sheet_refs_ok) == [], "URL Reference khop -> khong mismatch")

sheet_refs_stale = [("https://redmine.famishare.jp/issues/000000", "Ticket cu")]
mism3 = diff_ref_rows(md_refs, sheet_refs_stale)
check(len(mism3) == 1 and "Reference #1" in mism3[0], "phat hien dung Reference #1 lech URL")

# ---------------------------------------------------------------- _extract_hyperlink_target
url, label = _extract_hyperlink_target('=HYPERLINK("https://x.com/a", "Ticket #262274")')
check(url == "https://x.com/a" and label == "Ticket #262274", "tach dung url+label tu cong thuc HYPERLINK")

url2, label2 = _extract_hyperlink_target("https://x.com/plain")
check(url2 == "https://x.com/plain", "khong phai cong thuc -> coi ca chuoi la url (BA dan text thuong)")

print()
if fails:
    print(f"{len(fails)} FAIL:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("Tat ca PASS")
