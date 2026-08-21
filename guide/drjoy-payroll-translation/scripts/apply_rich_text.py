#!/usr/bin/env python3
"""Ghi nội dung có bold từng phần (partial bold) vào 1 hoặc nhiều cell Google Sheets.

Lý do cần script riêng: MCP tool `format_cells` (skill này đang dùng qua Google Sheets MCP) chỉ áp
được 1 format ĐỒNG NHẤT cho toàn bộ range — không bold được 1 cụm từ trong khi phần còn lại của CÙNG 1
cell vẫn chữ thường. Muốn bold từng phần trong 1 cell (ví dụ tiêu đề "Workform Fulltime" bold, phần diễn
giải bên dưới không bold) phải gọi trực tiếp Google Sheets API với field `textFormatRuns` — đúng kỹ
thuật skill `drjoy-ticket-requirements` đã dùng ở `scripts/sync_req_to_sheet.py` (xem `bold_runs()`,
`desc_cell()` ở đó). Script này dùng lại đúng cách lấy credentials (`scripts/credentials.json` +
`token-sheets.json` ở gốc repo, dùng chung — không cần đăng nhập lại nếu ticket-requirements đã auth).

Input: 1 cú pháp bold kiểu markdown rất hẹp — chỉ `**text**` để đánh dấu đoạn cần bold, viết ngay trong
chuỗi text bình thường (giữ nguyên `\n` để xuống dòng). Script tự bóc `**...**` ra thành `textFormatRuns`
và ghi text đã bỏ `**` vào cell.

Cách dùng — 1 cell:
    python apply_rich_text.py <spreadsheet_id> --range "SheetName!A1" --text "Câu đầu giữ nguyên.

**Workform Fulltime**
Giờ ưu tiên ban ngày request theo data working.

**Workform khác Fulltime**
Mô tả tiếp..."

Cách dùng — nhiều cell 1 lần (khuyến khích khi có nhiều item, đỡ tốn round-trip API):
    python apply_rich_text.py <spreadsheet_id> --batch-file items.json
    # items.json: [{"range": "Sheet!A1", "text": "..."}, {"range": "Sheet!A2", "text": "..."}, ...]

Không tự đoán sheetId — script tự gọi `spreadsheets().get()` để map tên sheet -> sheetId, nên chỉ cần
đưa đúng tên sheet (tab) là chạy được, không cần biết trước sheetId số.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

SCRIPTS = Path(__file__).resolve().parent

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def find_repo_root(start: Path) -> Path:
    for p in (start, *start.parents):
        if (p / "docs" / "tickets").is_dir():
            return p
    return start.parent


ROOT = find_repo_root(SCRIPTS)


def resolve_credential_paths() -> tuple[Path, Path]:
    """Ưu tiên credentials chung ở gốc repo `scripts/` (dùng chung với drjoy-ticket-requirements —
    không cần đăng nhập lại nếu đã auth từ skill đó), fallback về scripts/ riêng của skill này."""
    for base in (ROOT / "scripts", SCRIPTS):
        cred = base / "credentials.json"
        tok = base / "token-sheets.json"
        if cred.exists():
            return cred, tok
    return SCRIPTS / "credentials.json", SCRIPTS / "token-sheets.json"


def get_credentials(credentials_path: Path, token_path: Path):
    from google.auth.exceptions import RefreshError
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow

    creds = None
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if not creds or not creds.valid:
        refreshed = False
        if creds and creds.expired and creds.refresh_token:
            try:
                creds.refresh(Request())
                refreshed = True
            except RefreshError:
                creds = None
                token_path.unlink(missing_ok=True)
        if not refreshed:
            if not credentials_path.exists():
                raise FileNotFoundError(
                    f"Không thấy {credentials_path}. Cần file OAuth client credentials.json "
                    "(dùng chung với drjoy-ticket-requirements) trước khi chạy script này."
                )
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return creds


def parse_bold_markdown(raw: str) -> tuple[str, list[dict]]:
    """Bóc `**text**` ra khỏi `raw`, trả (text_sạch, textFormatRuns).

    Chỉ hỗ trợ bold — không hỗ trợ lồng nhau, không hỗ trợ italic/màu (dùng format_cells cho cả cell
    nếu cần các format khác đồng nhất; script này chỉ giải quyết đúng vấn đề partial-bold-trong-1-cell).
    """
    pattern = re.compile(r"\*\*(.+?)\*\*", re.S)
    out: list[str] = []
    bold_spans: list[tuple[int, int]] = []
    pos = 0
    cursor = 0
    for m in pattern.finditer(raw):
        out.append(raw[pos : m.start()])
        cursor += m.start() - pos
        start = cursor
        inner = m.group(1)
        out.append(inner)
        cursor += len(inner)
        bold_spans.append((start, cursor))
        pos = m.end()
    out.append(raw[pos:])
    text = "".join(out)

    if not text:
        return "", [{"startIndex": 0, "format": {"bold": False}}]

    boundaries: dict[int, bool] = {0: False}
    for s, e in bold_spans:
        if s < len(text):
            boundaries[s] = True
        if e < len(text):
            boundaries[e] = False
    runs = [{"startIndex": pos, "format": {"bold": boundaries[pos]}} for pos in sorted(boundaries) if pos < len(text)]
    return text, runs


def parse_a1_range(a1: str) -> tuple[str, int, int]:
    """'Sheet Name!B12' -> (sheet_name, row_index0, col_index0). Chỉ hỗ trợ 1 cell, không hỗ trợ range nhiều cell."""
    if "!" not in a1:
        raise ValueError(f"Range phải có dạng 'SheetName!A1', nhận: {a1!r}")
    sheet_name, cell = a1.rsplit("!", 1)
    sheet_name = sheet_name.strip("'")
    m = re.match(r"^([A-Za-z]+)(\d+)$", cell.strip())
    if not m:
        raise ValueError(f"Cell phải dạng 'A1' (1 cell, không phải range nhiều cell), nhận: {cell!r}")
    col_letters, row_num = m.groups()
    col = 0
    for ch in col_letters.upper():
        col = col * 26 + (ord(ch) - ord("A") + 1)
    return sheet_name, int(row_num) - 1, col - 1


def get_sheet_id_map(service, spreadsheet_id: str) -> dict[str, int]:
    meta = service.spreadsheets().get(spreadsheetId=spreadsheet_id, fields="sheets.properties").execute()
    return {s["properties"]["title"]: s["properties"]["sheetId"] for s in meta["sheets"]}


def build_update_request(sheet_id: int, row: int, col: int, text: str, runs: list[dict], wrap: bool) -> dict:
    cell_format = {"verticalAlignment": "MIDDLE"}
    if wrap:
        cell_format["wrapStrategy"] = "WRAP"
    return {
        "updateCells": {
            "range": {
                "sheetId": sheet_id,
                "startRowIndex": row,
                "endRowIndex": row + 1,
                "startColumnIndex": col,
                "endColumnIndex": col + 1,
            },
            "rows": [
                {
                    "values": [
                        {
                            "userEnteredValue": {"stringValue": text},
                            "textFormatRuns": runs,
                            "userEnteredFormat": cell_format,
                        }
                    ]
                }
            ],
            "fields": "userEnteredValue,textFormatRuns,userEnteredFormat(wrapStrategy,verticalAlignment)",
        }
    }


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("spreadsheet_id")
    parser.add_argument("--range", dest="range_", help="'SheetName!A1' — 1 cell duy nhất.")
    parser.add_argument("--text", help="Text có đánh dấu **bold** — dùng với --range.")
    parser.add_argument("--batch-file", help="JSON file: [{\"range\": \"Sheet!A1\", \"text\": \"...\"}]")
    parser.add_argument("--no-wrap", action="store_true", help="Không set wrap_strategy WRAP (mặc định có WRAP).")
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Chỉ in ra text sạch + vị trí bold sẽ ghi, KHÔNG gọi Google API / KHÔNG cần OAuth. "
             "Dùng để xác nhận trước khi ghi thật, đặc biệt khi mới setup OAuth lần đầu hoặc chưa chắc "
             "cú pháp **bold** đã đúng ý.",
    )
    args = parser.parse_args(argv)

    if bool(args.range_) == bool(args.batch_file):
        parser.error("Chọn đúng 1 trong 2: (--range + --text) HOẶC --batch-file.")

    items: list[dict] = []
    if args.batch_file:
        items = json.loads(Path(args.batch_file).read_text(encoding="utf-8"))
    else:
        if not args.text:
            parser.error("--range cần đi kèm --text.")
        items = [{"range": args.range_, "text": args.text}]

    if args.dry_run:
        for item in items:
            sheet_name, row, col = parse_a1_range(item["range"])
            text, runs = parse_bold_markdown(item["text"])
            bold_spans = [
                f"[{runs[i]['startIndex']}:{runs[i + 1]['startIndex']}]"
                for i in range(len(runs) - 1)
                if runs[i]["format"]["bold"]
            ]
            print(f"--- {item['range']} (sheet={sheet_name!r}, row={row}, col={col}) ---")
            print(f"text sạch: {text!r}")
            print(f"đoạn bold (offset ký tự): {bold_spans or '(không có)'}")
        print(f"[DRY-RUN] {len(items)} cell — KHÔNG có gì được ghi lên Google Sheet.")
        return 0

    from googleapiclient.discovery import build

    cred_path, token_path = resolve_credential_paths()
    creds = get_credentials(cred_path, token_path)
    service = build("sheets", "v4", credentials=creds)

    sheet_id_map = get_sheet_id_map(service, args.spreadsheet_id)

    requests = []
    for item in items:
        sheet_name, row, col = parse_a1_range(item["range"])
        if sheet_name not in sheet_id_map:
            print(f"[LỖI] Không thấy sheet '{sheet_name}' trong spreadsheet.", file=sys.stderr)
            return 2
        text, runs = parse_bold_markdown(item["text"])
        wrap = not args.no_wrap and not item.get("no_wrap", False)
        requests.append(build_update_request(sheet_id_map[sheet_name], row, col, text, runs, wrap))

    if not requests:
        print("[LỖI] Không có item nào để ghi.", file=sys.stderr)
        return 2

    service.spreadsheets().batchUpdate(spreadsheetId=args.spreadsheet_id, body={"requests": requests}).execute()
    print(f"[OK] Đã ghi {len(requests)} cell với partial bold.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
