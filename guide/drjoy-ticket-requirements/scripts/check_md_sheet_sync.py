#!/usr/bin/env python3
"""Kiem tra `.md` va Google Sheet co THAT SU khop nhau khong — doc truc tiep ca hai
ben roi so sanh, khong doan qua hash. Day la buoc CUOI CUNG bat buoc truoc khi bao
REQ da xong; khong dua vao viec "tin la da sync".

Usage: python check_md_sheet_sync.py <ticket_id>
Exit 0 = khop hoan toan. Exit 1 = lech — con trong ra dung REQ# / Reference # nao lech.
"""
from __future__ import annotations

import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sync_req_to_sheet import (  # noqa: E402
    ROOT,
    detect_req_layout,
    extract_link_label,
    extract_url,
    get_credentials,
    html_to_plain,
    load_ticket_config,
    parse_ref_rows,
    parse_rows,
    read_req_header,
    resolve_credential_paths,
)


def diff_req_descriptions(md_rows: list[dict], sheet_descriptions: list[str]) -> list[str]:
    """So sanh Description tung REQ. Ham thuan — test duoc khong can API.

    md_rows: output cua parse_rows() (co desc_html)
    sheet_descriptions: gia tri cot D tren Sheet, cung thu tu voi md_rows
    """
    mismatches: list[str] = []
    if len(md_rows) != len(sheet_descriptions):
        mismatches.append(
            f"So REQ lech: .md co {len(md_rows)} hang, Sheet co {len(sheet_descriptions)} hang"
        )
    for i, r in enumerate(md_rows):
        md_text = html_to_plain(r["desc_html"]).strip()
        sheet_text = (sheet_descriptions[i].strip() if i < len(sheet_descriptions) else "")
        if md_text != sheet_text:
            mismatches.append(f"REQ#{r['id']}: nội dung .md và Sheet KHÁC NHAU")
    return mismatches


def diff_ref_rows(md_refs: list[dict], sheet_refs: list[tuple[str, str]]) -> list[str]:
    """So sanh Reference Documents. sheet_refs = [(url, label), ...] doc tu Sheet.

    Ham thuan — test duoc khong can API.
    """
    mismatches: list[str] = []
    if len(md_refs) != len(sheet_refs):
        mismatches.append(
            f"Số Reference lệch: .md có {len(md_refs)} dòng, Sheet có {len(sheet_refs)} dòng"
        )
    for i, ref in enumerate(md_refs):
        sheet_url, _sheet_label = sheet_refs[i] if i < len(sheet_refs) else ("", "")
        if ref["url"] != sheet_url:
            mismatches.append(f"Reference #{ref['id']}: URL .md và Sheet KHÁC NHAU")
    return mismatches


def _extract_hyperlink_target(formula_or_value: str) -> tuple[str, str]:
    """Tach (url, label) tu gia tri o — co the la =HYPERLINK("url","label") hoac text thuong."""
    import re

    m = re.match(r'=HYPERLINK\("([^"]*)"\s*,\s*"([^"]*)"\)', formula_or_value or "", re.I)
    if m:
        return m.group(1), m.group(2)
    return (formula_or_value or "", formula_or_value or "")


def check(ticket_id: str) -> tuple[bool, list[str]]:
    md_path = ROOT / "docs" / "tickets" / ticket_id / "requirements.md"
    if not md_path.exists():
        return False, [f"Không thấy {md_path}"]

    md_rows = parse_rows(md_path)
    md_refs = parse_ref_rows(md_path)

    cfg = load_ticket_config(ticket_id)
    cred_path, token_path = resolve_credential_paths()
    creds = get_credentials(cred_path, token_path)

    from googleapiclient.discovery import build

    service = build("sheets", "v4", credentials=creds)
    spreadsheet_id = cfg["spreadsheet_id"]
    sheet_name = "1.REQ"

    # Description luon o cot D (index 3) — cot Update (neu co) chen SAU D, truoc Priority.
    # Goi de xac nhan sheet co ton tai dung cau truc, khong dung ket qua de doi cot Description.
    detect_req_layout(read_req_header(service, spreadsheet_id, sheet_name))

    start_row = 5
    n = max(len(md_rows), 1)
    desc_range = f"'{sheet_name}'!D{start_row}:D{start_row + n - 1}"
    desc_values = (
        service.spreadsheets().values().get(spreadsheetId=spreadsheet_id, range=desc_range).execute().get("values", [])
    )
    sheet_descriptions = [v[0] if v else "" for v in desc_values]

    mismatches = diff_req_descriptions(md_rows, sheet_descriptions)

    if md_refs:
        # Tim hang bat dau Reference tren Sheet (giong find_ref_data_start_row nhung doc formula)
        col_b = (
            service.spreadsheets()
            .values()
            .get(spreadsheetId=spreadsheet_id, range=f"'{sheet_name}'!B1:B200")
            .execute()
            .get("values", [])
        )
        ref_start = None
        for i, row in enumerate(col_b):
            if row and str(row[0]).strip() == "2. Reference Documents":
                ref_start = i + 3
                break
        if ref_start is not None:
            ref_range = f"'{sheet_name}'!D{ref_start + 1}:D{ref_start + len(md_refs)}"
            ref_values = (
                service.spreadsheets()
                .values()
                .get(spreadsheetId=spreadsheet_id, range=ref_range, valueRenderOption="FORMULA")
                .execute()
                .get("values", [])
            )
            sheet_refs = [_extract_hyperlink_target(v[0] if v else "") for v in ref_values]
            mismatches.extend(diff_ref_rows(md_refs, sheet_refs))
        else:
            mismatches.append("Không tìm thấy section '2. Reference Documents' trên Sheet để so sánh")

    return (not mismatches, mismatches)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python check_md_sheet_sync.py <ticket_id>", file=sys.stderr)
        return 2
    ticket_id = sys.argv[1]
    ok, mismatches = check(ticket_id)
    if ok:
        print(f"{ticket_id}: OK — .md và Sheet khớp hoàn toàn")
        return 0
    print(f"{ticket_id}: LỆCH — Sheet đang là bản CŨ, chạy sync_req_to_sheet.py trước khi báo xong")
    for m in mismatches:
        print("  -", m)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
