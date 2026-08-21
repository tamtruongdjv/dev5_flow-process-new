#!/usr/bin/env python3
"""Test logic cột Update + phát hiện BA sửa tay — không gọi Google API."""
from __future__ import annotations

import sys
from pathlib import Path

# Console Windows hay la cp932/cp1258 — ep UTF-8 de in duoc tieng Viet/JP
for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sync_req_to_sheet import (  # noqa: E402
    BLUE,
    KEEP_TEXT,
    check_manual_edit,
    detect_out_of_scope_changes,
    detect_req_layout,
    has_any_change,
    next_update_header,
    snapshot_of,
    update_cell,
)

fails: list[str] = []


def check(cond: bool, label: str) -> None:
    print(f"{'OK  ' if cond else 'FAIL'}: {label}")
    if not cond:
        fails.append(label)


def format_at(runs: list[dict], pos: int) -> dict:
    """Format hieu luc tai vi tri `pos` (runs da sort tang dan)."""
    val: dict = {}
    for r in runs:
        if r["startIndex"] <= pos:
            val = r["format"]
        else:
            break
    return val


def range_has(runs: list[dict], text: str, substring: str, *, key: str, value=True) -> bool:
    """True neu MOI ky tu cua `substring` (tim trong `text`) co runs[key] == value.

    Dung thay cho dem so luong run, vi bold_runs() co the tach them boundary
    (vd nhan 'Update:') ngay giua vung mau/gach ma khong doi y nghia mau/gach.
    """
    start = text.index(substring)
    return all(format_at(runs, start + i).get(key) == value for i in range(len(substring)))


# ---------------------------------------------------------------- layout
H_NO_UPDATE = ["ID", "Description", "Priority", "Status", "Notes", "Date"]
H_ONE = ["ID", "Description", "Update 2026/08/07", "Priority", "Status", "Notes", "Date"]
H_TWO = ["ID", "Description", "Update 2026/08/07", "Update 2026/08/12", "Priority", "Status", "Notes", "Date"]

check(detect_req_layout(H_NO_UPDATE)["update_col_count"] == 0, "layout: chua co cot Update -> 0")
check(detect_req_layout(H_ONE)["update_col_count"] == 1, "layout: 1 cot Update -> 1 (bug cu tra 0)")
check(detect_req_layout(H_TWO)["update_col_count"] == 2, "layout: 2 cot Update -> 2")
check(detect_req_layout(H_TWO)["total_cols"] == 8, "layout: total_cols dem du")
check(
    detect_req_layout(H_TWO)["update_headers"] == ["Update 2026/08/07", "Update 2026/08/12"],
    "layout: liet ke dung ten cac cot Update",
)

# ---------------------------------------------------------------- REQ khong doi
same = "AT0073 Work Report\nHiện tại: Xuất 1 file.\nUpdate: Thêm pulldown."
cell = update_cell(same, same)
check(cell["userEnteredValue"]["stringValue"] == KEEP_TEXT, f"khong doi -> ghi '{KEEP_TEXT}'")
check(
    all("strikethrough" not in r["format"] and "foregroundColor" not in r["format"] for r in cell["textFormatRuns"]),
    "khong doi -> text thuong, khong gach khong mau",
)

# ---------------------------------------------------------------- REQ bi SUA (replace)
old = "AT0073 Work Report\nUpdate: Thêm pulldown 出力単位 với 2 option."
new = "AT0073 Work Report\nUpdate: Thêm pulldown 出力単位 với 3 option, default「1ファイル」."
cell = update_cell(old, new)
text = cell["userEnteredValue"]["stringValue"]
runs = cell["textFormatRuns"]

check("AT0073 Work Report" in text, "sua -> dong khong doi van xuat hien (day du ngu canh)")
check("2 option" in text, "sua -> dong CU (bi thay) van con trong o, de nguoi doc so sanh")
check("3 option" in text, "sua -> dong MOI cung co trong o")

old_line = old.splitlines()[1]
new_line = new.splitlines()[1]
check(range_has(runs, text, old_line, key="strikethrough"), "sua -> dong CU gach ngang toan bo")
check(range_has(runs, text, old_line, key="foregroundColor", value=BLUE), "sua -> dong CU cung mau xanh (gach + xanh)")
check(range_has(runs, text, new_line, key="foregroundColor", value=BLUE), "sua -> dong MOI mau xanh")
check(
    not any(format_at(runs, text.index(new_line) + i).get("strikethrough") for i in range(len(new_line))),
    "sua -> dong MOI khong gach",
)

s = text.index(old_line)
b = text.index(new_line)
check(s < b, "dong cu (gach) hien truoc, dong moi (xanh) hien sau")
check(text[:s].rstrip("\n") == new.splitlines()[0], "phan truoc doan doi la dong khong doi, giu chu den")
check([r["startIndex"] for r in runs] == sorted(r["startIndex"] for r in runs), "runs sort tang dan")
check(runs[0]["startIndex"] == 0, "run dau tien bat dau tu index 0")
check(all(r["startIndex"] < len(text) for r in runs), "moi run nam trong do dai text")
check(
    format_at(runs, 0).get("bold") is True,
    "sua -> tieu de van duoc bold (khong bi mau/gach de lop)",
)

# ---------------------------------------------------------------- REQ THEM dong moi (insert thuan)
old2 = "AT0073 Work Report\nUpdate: Thêm pulldown A."
new2 = "AT0073 Work Report\nUpdate: Thêm pulldown A.\nUpdate: Thêm pulldown B."
cell = update_cell(old2, new2)
text2 = cell["userEnteredValue"]["stringValue"]
runs2 = cell["textFormatRuns"]
check(text2 == new2, "them dong moi -> khong mat dong cu nao (chi them, khong sua)")
check(
    not any(r["format"].get("strikethrough") for r in runs2),
    "them dong moi (insert thuan) -> khong co gach ngang nao",
)
check(
    range_has(runs2, text2, "Update: Thêm pulldown B.", key="foregroundColor", value=BLUE),
    "them dong moi -> dong vua them mau xanh toan bo",
)
check(
    not any(format_at(runs2, i).get("foregroundColor") == BLUE for i in range(len("AT0073 Work Report"))),
    "them dong moi -> dong tieu de KHONG bi tinh nham la xanh",
)

# ---------------------------------------------------------------- REQ XOA dong (delete thuan)
old3 = "AT0073 Work Report\nUpdate: Thêm pulldown A.\nUpdate: Thêm pulldown B."
new3 = "AT0073 Work Report\nUpdate: Thêm pulldown A."
cell = update_cell(old3, new3)
text3 = cell["userEnteredValue"]["stringValue"]
runs3 = cell["textFormatRuns"]
check("Update: Thêm pulldown B." in text3, "xoa dong -> dong bi xoa VAN con hien trong o (gach de biet da xoa)")
check(
    range_has(runs3, text3, "Update: Thêm pulldown B.", key="strikethrough"),
    "xoa dong -> dong bi xoa gach ngang toan bo",
)
check(
    range_has(runs3, text3, "Update: Thêm pulldown B.", key="foregroundColor", value=BLUE),
    "xoa dong -> doan gach cung mau xanh",
)

# ---------------------------------------------------------------- REQ moi
cell = update_cell(None, new)
runs4 = cell["textFormatRuns"]
check(
    all(r["format"].get("foregroundColor") == BLUE for r in runs4),
    "REQ moi -> toan bo mau xanh",
)
check(format_at(runs4, 0).get("bold") is True, "REQ moi -> tieu de van bold dung nhu Description")

# ---------------------------------------------------------------- guard pham vi Mode B (FC-07 #273663)
# REQ da tung Approved (locked=True) — guard hoat dong day du nhu truoc.
prev_snap = {
    "1": {"desc": "Noi dung REQ 1 cu.", "locked": True},
    "2": {"desc": "Noi dung REQ 2 cu.", "locked": True},
}
rows_no_change = [
    {"id": "1", "desc_html": "Noi dung REQ 1 cu."},
    {"id": "2", "desc_html": "Noi dung REQ 2 cu."},
]
check(
    detect_out_of_scope_changes(rows_no_change, prev_snap, set()) == [],
    "guard pham vi: khong REQ nao doi -> khong vi pham du allow-req rong",
)

rows_allowed_change = [
    {"id": "1", "desc_html": "Noi dung REQ 1 MOI."},
    {"id": "2", "desc_html": "Noi dung REQ 2 cu."},
]
check(
    detect_out_of_scope_changes(rows_allowed_change, prev_snap, {"1"}) == [],
    "guard pham vi: REQ doi NAM TRONG allow-req -> khong vi pham",
)

rows_out_of_scope = [
    {"id": "1", "desc_html": "Noi dung REQ 1 MOI (dung allow-req)."},
    {"id": "2", "desc_html": "Noi dung REQ 2 MOI (KHONG khai bao allow-req)."},
]
violations = detect_out_of_scope_changes(rows_out_of_scope, prev_snap, {"1"})
check(violations == ["2"], "guard pham vi: REQ doi nhung KHONG nam trong allow-req -> bi flag")

rows_new_req = [
    {"id": "1", "desc_html": "Noi dung REQ 1 cu."},
    {"id": "3", "desc_html": "REQ hoan toan moi, chua co trong snapshot."},
]
check(
    detect_out_of_scope_changes(rows_new_req, prev_snap, set()) == [],
    "guard pham vi: REQ moi xuat hien (khong co trong snapshot) -> KHONG tinh la vi pham",
)

check(
    has_any_change(rows_no_change, prev_snap) is False,
    "khong REQ nao doi -> has_any_change False (khong tao cot Update moi)",
)
check(
    has_any_change(rows_allowed_change, prev_snap) is True,
    "co 1 REQ doi -> has_any_change True",
)
check(
    has_any_change(rows_new_req, prev_snap) is True,
    "co REQ moi xuat hien -> has_any_change True (van can tao cot)",
)

# ---------------------------- REQ CHUA TUNG Approved (dang hoan thien draft qua Q&A, chot BA 2026-08-21)
prev_snap_draft = {
    "1": {"desc": "REQ 1 con thieu, cho Q&A.", "locked": False},  # In Progress lan sync truoc
    "2": {"desc": "Noi dung REQ 2 cu.", "locked": True},  # da Approved tu truoc
}
rows_draft_filled = [
    {"id": "1", "desc_html": "REQ 1 da dien day du sau khi Q&A Resolved.", "status": "Approved"},
    {"id": "2", "desc_html": "Noi dung REQ 2 cu.", "status": "Approved"},
]
check(
    has_any_change(rows_draft_filled, prev_snap_draft) is False,
    "REQ chua tung Approved duoc dien Q&A lan dau -> KHONG tinh la 'thay doi', khong tao cot Update",
)
check(
    detect_out_of_scope_changes(rows_draft_filled, prev_snap_draft, set()) == [],
    "REQ chua tung Approved doi Description -> guard --allow-req KHONG chan (khong phai sua sau khi chot)",
)

rows_draft_and_approved_change = [
    {"id": "1", "desc_html": "REQ 1 da dien day du sau khi Q&A Resolved.", "status": "Approved"},
    {"id": "2", "desc_html": "Noi dung REQ 2 DA SUA sau khi chot.", "status": "Approved"},
]
check(
    has_any_change(rows_draft_and_approved_change, prev_snap_draft) is True,
    "REQ#2 da Approved tu truoc ma doi tiep -> co thay doi thuc su, tao cot Update",
)
check(
    detect_out_of_scope_changes(rows_draft_and_approved_change, prev_snap_draft, set()) == ["2"],
    "REQ#2 da Approved doi ma khong khai bao --allow-req -> bi flag; REQ#1 (chua tung chot) khong bi flag",
)

new_snap = snapshot_of(rows_draft_and_approved_change, prev_snap_draft)
check(new_snap["1"]["locked"] is True, "snapshot_of: REQ#1 lan nay Status=Approved -> tu do khoa (locked) cho lan sau")
check(new_snap["2"]["locked"] is True, "snapshot_of: REQ#2 da locked tu truoc -> giu locked")

# ---------------------------------------------------------------- ten cot
check(next_update_header([], "2026/08/07") == "Update 2026/08/07", "cot dau tien")
check(
    next_update_header(["Update 2026/08/07"], "2026/08/12") == "Update 2026/08/12",
    "cot thu 2 khac ngay",
)
check(
    next_update_header(["Update 2026/08/07"], "2026/08/07") == "Update 2026/08/07 (2)",
    "trung ngay -> them hau to (2)",
)
check(
    next_update_header(["Update 2026/08/07", "Update 2026/08/07 (2)"], "2026/08/07")
    == "Update 2026/08/07 (3)",
    "trung ngay lan 3 -> (3)",
)

# ---------------------------------------------------------------- BA sua tay
import tempfile  # noqa: E402

with tempfile.TemporaryDirectory() as td:
    p = Path(td) / "requirements.md"
    p.write_text("noi dung goc", encoding="utf-8")
    import sync_req_to_sheet as m  # noqa: E402

    h0 = m.md_fingerprint(p)

    check(check_manual_edit("x", p, {}) is None, "chua co state -> khong canh bao")
    check(check_manual_edit("x", p, {"requirements_md_hash": h0}) is None, "hash khop -> khong canh bao")

    p.write_text("BA sua tay", encoding="utf-8")
    h1 = m.md_fingerprint(p)
    check(check_manual_edit("x", p, {"requirements_md_hash": h0}) is not None, "hash lech -> canh bao")
    check(
        check_manual_edit("x", p, {"requirements_md_hash": h0, "ba_ack": {"hash": h1}}) is None,
        "BA da xac nhan -> KHONG hoi lai",
    )
    p.write_text("BA sua tiep lan 2", encoding="utf-8")
    check(
        check_manual_edit("x", p, {"requirements_md_hash": h0, "ba_ack": {"hash": h1}}) is not None,
        "BA sua tiep sau khi ack -> hoi lai lan moi",
    )

print()
if fails:
    print(f"{len(fails)} FAIL:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("Tat ca PASS")
