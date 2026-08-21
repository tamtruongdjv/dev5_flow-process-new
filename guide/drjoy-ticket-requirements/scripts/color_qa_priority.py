#!/usr/bin/env python3
"""To do cot 優先度 (Priority) = High tren tab Q&A (2b hoac 2.Q&A).

Chay SAU MOI LAN ghi/sua Q&A len Sheet — khong phu thuoc nho lam tay qua MCP.
Usage: python color_qa_priority.py {ticket_id}
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from sync_req_to_sheet import (  # noqa: E402
    RED,
    get_credentials,
    load_ticket_config,
    resolve_credential_paths,
    resolve_sheet_id,
)

PRIORITY_COL = 2  # cot C (0-indexed: A=0, B=1, C=2)
QA_SHEET_CANDIDATES = ("2b.Q&A (JP⇄VN)", "2b", "2.Q&A")


def find_qa_sheet_name(sheet_titles: list[str]) -> str:
    """Chon dung tab Q&A trong danh sach sheet — ten tab khong co dinh (2b hoac 2.Q&A)."""
    for candidate in QA_SHEET_CANDIDATES:
        for t in sheet_titles:
            if t == candidate or t.startswith(candidate):
                return t
    raise ValueError(f"Khong tim thay tab Q&A trong danh sach sheet: {sheet_titles}")


def build_priority_color_requests(sheet_id: int, priorities: list[str], start_row: int) -> list[dict]:
    """Sinh batchUpdate request repeatCell: High -> do, khac -> mac dinh (den).

    Tach thanh ham thuan (khong goi API) de test duoc khong can Google credentials.
    """
    requests: list[dict] = []
    for i, raw in enumerate(priorities):
        priority = (raw or "").strip()
        if not priority:
            continue
        text_format = {"foregroundColor": RED} if priority == "High" else {}
        requests.append(
            {
                "repeatCell": {
                    "range": {
                        "sheetId": sheet_id,
                        "startRowIndex": start_row + i,
                        "endRowIndex": start_row + i + 1,
                        "startColumnIndex": PRIORITY_COL,
                        "endColumnIndex": PRIORITY_COL + 1,
                    },
                    "cell": {"userEnteredFormat": {"textFormat": text_format}},
                    "fields": "userEnteredFormat.textFormat.foregroundColor",
                }
            }
        )
    return requests


def color_priority_column(
    service, spreadsheet_id: str, sheet_name: str, start_row: int = 2, max_rows: int = 100
) -> int:
    sheet_id = resolve_sheet_id(service, spreadsheet_id, sheet_name)
    col_range = f"'{sheet_name}'!C{start_row + 1}:C{start_row + max_rows}"
    values = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=spreadsheet_id, range=col_range)
        .execute()
        .get("values", [])
    )
    priorities = [row[0] if row else "" for row in values]
    requests = build_priority_color_requests(sheet_id, priorities, start_row)
    if requests:
        service.spreadsheets().batchUpdate(spreadsheetId=spreadsheet_id, body={"requests": requests}).execute()
    return len(requests)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ticket")
    args = parser.parse_args()

    cfg = load_ticket_config(args.ticket)
    cred_path, token_path = resolve_credential_paths()
    creds = get_credentials(cred_path, token_path)

    from googleapiclient.discovery import build

    service = build("sheets", "v4", credentials=creds)
    meta = (
        service.spreadsheets()
        .get(spreadsheetId=cfg["spreadsheet_id"], fields="sheets.properties.title")
        .execute()
    )
    titles = [s["properties"]["title"] for s in meta.get("sheets", [])]
    sheet_name = find_qa_sheet_name(titles)

    n = color_priority_column(service, cfg["spreadsheet_id"], sheet_name)
    print(f"{args.ticket}: to mau {n} o Priority tren tab '{sheet_name}'")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
