#!/usr/bin/env python3
"""Test hyperlink Reference Documents + to mau Priority — khong goi Google API."""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sync_req_to_sheet import (  # noqa: E402
    RED,
    append_blank_surplus_requests,
    append_split_row_requests,
    bold_runs,
    build_ref_row_values,
    extract_link_label,
    extract_url,
    hyperlink_cell,
    parse_ref_rows,
    priority_cell,
)

fails: list[str] = []


def check(cond: bool, label: str) -> None:
    print(f"{'OK  ' if cond else 'FAIL'}: {label}")
    if not cond:
        fails.append(label)


# ---------------------------------------------------------------- extract_link_label
a_tag = '<a href="https://redmine.famishare.jp/issues/262274">Ticket #262274</a>'
check(extract_link_label(a_tag) == "Ticket #262274", "lay dung anchor text lam label")
check(extract_url(a_tag) == "https://redmine.famishare.jp/issues/262274", "url van dung nhu cu")

bare_url_as_text = '<a href="https://x.com/a">https://x.com/a</a>'
check(extract_link_label(bare_url_as_text) == "https://x.com/a", "BA dan URL tran -> fallback ve URL")

no_a_tag = "https://x.com/plain"
check(extract_link_label(no_a_tag) == "https://x.com/plain", "khong co the <a> -> fallback URL")

empty_anchor = '<a href="https://x.com/b"></a>'
check(extract_link_label(empty_anchor) == "https://x.com/b", "anchor text rong -> fallback URL")

# ---------------------------------------------------------------- hyperlink_cell
cell = hyperlink_cell("https://x.com/a", "Figma AT0073")
check("formulaValue" in cell["userEnteredValue"], "hyperlink_cell dung formulaValue, khong phai stringValue")
check(
    cell["userEnteredValue"]["formulaValue"] == '=HYPERLINK("https://x.com/a", "Figma AT0073")',
    "formula HYPERLINK dung cu phap",
)

quoted = hyperlink_cell('https://x.com/a"b', 'label "co ngoac"')
check('""' in quoted["userEnteredValue"]["formulaValue"], "dau ngoac kep trong url/label duoc escape")

# ---------------------------------------------------------------- priority_cell
high = priority_cell("High")
check(
    high["userEnteredFormat"]["textFormat"].get("foregroundColor") == RED,
    "Priority High -> foregroundColor do",
)
normal = priority_cell("Normal")
check(
    "foregroundColor" not in normal["userEnteredFormat"]["textFormat"],
    "Priority Normal -> khong set foregroundColor (mac dinh den)",
)
low = priority_cell("Low")
check(
    "foregroundColor" not in low["userEnteredFormat"]["textFormat"],
    "Priority Low -> khong set foregroundColor",
)
check(priority_cell("")["userEnteredFormat"] is not None, "Priority rong van tra ve cell hop le")

# ---------------------------------------------------------------- field mask tach rieng
requests: list[dict] = []
append_split_row_requests(
    requests,
    sheet_id=1,
    row_idx=0,
    head=[{"a": 1}],
    priority=high,
    tail=[{"b": 2}],
    update_col_count=0,
)
check(len(requests) == 3, "append_split_row_requests tao dung 3 range (head/priority/tail)")

head_req, priority_req, tail_req = requests
check(
    "foregroundColor" not in head_req["updateCells"]["fields"],
    "field mask head KHONG co foregroundColor (khong dam BA to mau tay o Description)",
)
check(
    "foregroundColor" in priority_req["updateCells"]["fields"],
    "field mask Priority CO foregroundColor",
)
check(
    "foregroundColor" not in tail_req["updateCells"]["fields"],
    "field mask tail (Status/Notes/Date) KHONG co foregroundColor",
)
check(
    priority_req["updateCells"]["range"]["startColumnIndex"] == 4,
    "Priority dung o cot index 4 (C=2,D=3 -> Priority=4) khi khong co cot Update",
)
check(
    tail_req["updateCells"]["range"]["startColumnIndex"] == 5,
    "Tail bat dau ngay sau Priority (index 5)",
)

# voi 2 cot Update, Priority phai dich sang phai tuong ung
requests2: list[dict] = []
append_split_row_requests(requests2, 1, 0, [{"a": 1}], high, [{"b": 2}], update_col_count=2)
check(
    requests2[1]["updateCells"]["range"]["startColumnIndex"] == 6,
    "co 2 cot Update -> Priority dich sang index 6 (4+2)",
)

# ---------------------------------------------------------------- build_ref_row_values dung hyperlink
layout = {"update_col_count": 0, "total_cols": 6}
ref = {"id": "1", "url": "https://x.com/a", "label": "Figma AT0073", "notes": "n", "date": "2026-08-07"}
vals = build_ref_row_values(ref, layout)
check(
    "formulaValue" in vals[1]["userEnteredValue"],
    "build_ref_row_values dung hyperlink_cell cho cot URL",
)
check(
    "Figma AT0073" in vals[1]["userEnteredValue"]["formulaValue"],
    "label hien dung trong formula",
)

ref_no_label = {"id": "2", "url": "https://x.com/b", "notes": "", "date": ""}
vals2 = build_ref_row_values(ref_no_label, layout)
check(
    "https://x.com/b" in vals2[1]["userEnteredValue"]["formulaValue"],
    "thieu label -> fallback dung URL lam label",
)

# ---------------------------------------------------------------- parse_ref_rows: doc header that,
# khong doan vi tri co dinh (BA review 2026-08-17, #269855): #269855/#273969 dung
# thu tu # | URL | 記入日 | Ghi chú, nhung #272614 lai dung # | URL | 備考/Notes | 記入日
# (NGUOC lai) — code cu gia dinh vi tri co dinh nen dung ticket nay thi sai ticket kia.
REF_MD_DATE_THEN_NOTES = """## 2. Reference Documents

<table>
<thead>
<tr><th>#</th><th>URL</th><th>記入日</th><th>Ghi chú</th></tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td><a href="https://x.com/a">Figma AT0073</a></td>
<td>2026-08-14</td>
<td>Day la ghi chu, khong phai ngay</td>
</tr>
</tbody>
</table>
"""
with tempfile.TemporaryDirectory() as td:
    p = Path(td) / "ref.md"
    p.write_text(REF_MD_DATE_THEN_NOTES, encoding="utf-8")
    ref_rows = parse_ref_rows(p)
    check(len(ref_rows) == 1, "parse_ref_rows doc dung 1 hang (thu tu 記入日 truoc Ghi chú)")
    check(
        ref_rows[0]["date"] == "2026-08-14",
        f"cot header 記入日 phai vao field 'date' — thuc te: {ref_rows[0].get('date')!r}",
    )
    check(
        ref_rows[0]["notes"] == "Day la ghi chu, khong phai ngay",
        f"cot header Ghi chú phai vao field 'notes' — thuc te: {ref_rows[0].get('notes')!r}",
    )

REF_MD_NOTES_THEN_DATE = """## 2. Reference Documents

<table>
<thead>
<tr><th>#</th><th>URL</th><th>備考/Notes</th><th>記入日</th></tr>
</thead>
<tbody>
<tr>
<td>1</td>
<td><a href="https://x.com/b">Ticket #262274</a></td>
<td>Day la ghi chu, khong phai ngay</td>
<td>2026-08-07</td>
</tr>
</tbody>
</table>
"""
with tempfile.TemporaryDirectory() as td:
    p2 = Path(td) / "ref2.md"
    p2.write_text(REF_MD_NOTES_THEN_DATE, encoding="utf-8")
    ref_rows2 = parse_ref_rows(p2)
    check(len(ref_rows2) == 1, "parse_ref_rows doc dung 1 hang (thu tu Ghi chú truoc 記入日, nhu #272614)")
    check(
        ref_rows2[0]["date"] == "2026-08-07",
        f"cot header 記入日 phai vao field 'date' du dung sau — thuc te: {ref_rows2[0].get('date')!r}",
    )
    check(
        ref_rows2[0]["notes"] == "Day la ghi chu, khong phai ngay",
        f"cot header 備考/Notes phai vao field 'notes' du dung truoc — thuc te: {ref_rows2[0].get('notes')!r}",
    )

# ---------------------------------------------------------------- append_blank_surplus_requests:
# GIU cot ID (BA review 2026-08-17, #269855): ban cu xoa ca cot C (ID) cua cac
# dong template chua dung -> Sheet mat het so thu tu 3..8, chi dong 9 tro di
# (ngoai vong lap 8 dong) la con so. Cot ID phai duoc GIU NGUYEN, chi xoa tu D.
surplus_layout = {"total_cols": 6}
surplus_requests: list[dict] = []
append_blank_surplus_requests(surplus_requests, sheet_id=1, start_row=5, filled_count=2, layout=surplus_layout, end_col=8)
check(len(surplus_requests) == 6, "REQ con 2 dong dien -> xoa 6 dong template con lai (3..8)")
check(
    all(req["updateCells"]["range"]["startColumnIndex"] == 3 for req in surplus_requests),
    "startColumnIndex phai la 3 (cot D), KHONG duoc la 2 (cot C = ID) — neu khong se xoa mat so thu tu",
)
check(
    all(len(req["updateCells"]["rows"][0]["values"]) == 5 for req in surplus_requests),
    "moi dong xoa chi co 5 cell (D..H), khong tinh cot ID",
)
row_indices = [req["updateCells"]["range"]["startRowIndex"] for req in surplus_requests]
check(row_indices == list(range(6, 12)), f"xoa dung tu dong 7 (index 6) den dong 12 (index 11) — thuc te: {row_indices}")

surplus_requests_full: list[dict] = []
append_blank_surplus_requests(surplus_requests_full, sheet_id=1, start_row=5, filled_count=8, layout=surplus_layout, end_col=8)
check(len(surplus_requests_full) == 0, "REQ du 8 dong -> khong con dong template thua de xoa")

# ---------------------------------------------------------------- bold_runs: tieu de nhieu dong
# (BA review 2026-08-17, #269855): 1 REQ anh huong nhieu man hinh -> tieu de la
# NHIEU dong lien tiep ("AT0001...\nAT0000 TOP\n\nHien tai:..."). Code cu chi
# bold den "\n" dau tien nen dong tieu de thu 2 (AT0000 TOP) bi mat in dam.
def is_bold_at(runs: list[dict], pos: int) -> bool:
    current = False
    for run in runs:
        if run["startIndex"] > pos:
            break
        current = run["format"].get("bold", False)
    return current


multi_title_text = "AT0001 出勤簿 (Work Report)\nAT0000 TOP\n\nHiện tại:\n• abc\n\nUpdate:\n• xyz"
runs = bold_runs(multi_title_text)
check(is_bold_at(runs, 0), "dong tieu de 1 (AT0001) phai bold")
idx_at0000 = multi_title_text.index("AT0000 TOP")
check(is_bold_at(runs, idx_at0000), "dong tieu de 2 (AT0000 TOP) phai bold — day la bug #269855")
idx_after_blank = multi_title_text.index("Hiện tại:") - 1
check(not is_bold_at(runs, idx_after_blank), "dong trong sau tieu de KHONG bold")
check(is_bold_at(runs, multi_title_text.index("Hiện tại:")), "nhan 'Hiện tại:' phai bold")

single_title_text = "AT0073 帳票作成 (tạo report)\n\nHiện tại:\n• abc"
runs2 = bold_runs(single_title_text)
check(is_bold_at(runs2, 0), "tieu de 1 dong (truong hop cu) van bold binh thuong")
check(not is_bold_at(runs2, single_title_text.index("Hiện tại:") - 1), "dong trong sau tieu de 1 dong KHONG bold")

print()
if fails:
    print(f"{len(fails)} FAIL:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("Tat ca PASS")
