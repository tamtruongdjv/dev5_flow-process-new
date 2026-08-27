#!/usr/bin/env python3
"""Theo dõi Q&A nào đã áp vào requirements.md — tránh đọc/áp trùng khi ticket có
nhiều Q&A và Status đổi qua lại (In Progress <-> Resolved nhiều lần).

Không đụng requirements.md / qa-proposed.md / bất kỳ ô nào trên Sheet — chỉ ghi
vào `.skill-state.json` (file trạng thái nội bộ, giống cách `req_snapshot` đã
lưu từ trước). Xem thiết kế: SKILL.md hỏi-đáp 2026-08-25 (#273969) — BA hỏi
"đánh dấu này có đụng vào nội dung REQ/Q&A không" -> không, tách hoàn toàn.

Cách dùng (Mode B, TRƯỚC bước map Q -> bullet):

    python scripts/qa_apply_tracker.py status {ticket}
        -> liệt kê Q# cần áp (pending), Q# đã áp rồi khỏi đọc lại (up_to_date),
           Q# Rejected nhưng trước đó đã lỡ áp (rejected_needs_review — cần rà
           gỡ khỏi REQ), Q# chưa actionable (New/Doing/Rejected chưa từng áp).

    python scripts/qa_apply_tracker.py mark {ticket} --q 1 2 3 --req 1
        -> SAU KHI đã ghi xong vào requirements.md, đánh dấu Q1,Q2,Q3 là đã áp
           vào REQ#1 — lưu hash câu trả lời hiện tại. Lần "status" sau, nếu ai
           đó sửa lại câu trả lời (dù Status vẫn Resolved) thì hash đổi ->
           quay lại pending, không bị coi nhầm là "đã áp nên bỏ qua".

Không thay thế đọc hiểu của agent — chỉ là lưới an toàn phụ cho ticket nhiều
Q&A, nơi đọc mắt dễ sót. Vẫn phải đọc nội dung câu trả lời trước khi áp.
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
    get_credentials,
    load_state,
    load_ticket_config,
    resolve_credential_paths,
    save_state,
)

QA_SHEET_CANDIDATES = ("2b.Q&A (JP⇄VN)", "2b", "2.Q&A")
ACTIONABLE_STATUS = {"Resolved", "Done"}
DATA_START_ROW = 3  # hang 1-2 la header, du lieu tu hang 3 (xem investigation-qa-sync.md)

# Cot theo dung thu tu investigation-qa-sync.md §Cot chuan (A..N, 0-indexed):
COL_NUM, COL_SCREEN, COL_PRIORITY, COL_ASKER, COL_DATE, COL_STATUS, COL_SPEC_CHANGE = range(7)
COL_Q_VN, COL_A_VN, COL_A_VN_BY, COL_Q_JP, COL_A_JP, COL_A_JP_BY, COL_NOTE = range(7, 14)


def find_qa_sheet_name(sheet_titles: list[str]) -> str:
    """Chon dung tab Q&A trong danh sach sheet — giong het color_qa_priority.py.

    Trung lap co chu dich: qa_apply_tracker.py duoc thiet ke chay doc lap
    (khong import color_qa_priority de tranh phu thuoc cheo khong can thiet).
    """
    for candidate in QA_SHEET_CANDIDATES:
        for t in sheet_titles:
            if t == candidate or t.startswith(candidate):
                return t
    raise ValueError(f"Khong tim thay tab Q&A trong danh sach sheet: {sheet_titles}")


def _cell(row: list[str], idx: int) -> str:
    return row[idx].strip() if idx < len(row) and row[idx] else ""


def parse_qa_rows(raw_rows: list[list[str]]) -> list[dict]:
    """raw_rows = gia tri tho tu Sheet (A:N, bat dau tu hang du lieu that, hang 3).

    Ham thuan — test duoc khong can Google API. Bo qua hang trong (khong co #).
    """
    rows: list[dict] = []
    for raw in raw_rows:
        num = _cell(raw, COL_NUM)
        if not num:
            continue
        rows.append(
            {
                "num": num,
                "screen_id": _cell(raw, COL_SCREEN),
                "priority": _cell(raw, COL_PRIORITY),
                "status": _cell(raw, COL_STATUS),
                "q_vn": _cell(raw, COL_Q_VN),
                "a_vn": _cell(raw, COL_A_VN),
                "q_jp": _cell(raw, COL_Q_JP),
                "a_jp": _cell(raw, COL_A_JP),
            }
        )
    return rows


def answer_fingerprint(a_jp: str, a_vn: str) -> str:
    """Hash noi dung tra loi hien tai — doi 1 trong 2 (JP hoac VN sua lai) deu ra hash moi.

    Dung ca 2 (khong chi uu tien 回答_JP) vi Mode B cho phep BA chi dinh dung
    回答_VN khi can (investigation-qa-sync.md): "Resolved/Done + co 回答_JP
    (hoac 回答_VN neu BA chi dinh)" — hash phai nhay voi ca 2 nguon.
    """
    import hashlib

    joined = f"{a_jp.strip()}␟{a_vn.strip()}"
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()[:16]


def classify_qa(rows: list[dict], applied_state: dict) -> dict[str, list[dict]]:
    """Phan loai Q# theo Status hien tai + so fingerprint voi lan da danh dau.

    Ham thuan — test duoc khong can Google API.

    - pending: Resolved/Done, CHUA co trong applied_state hoac fingerprint doi
      (cau tra loi sua lai sau khi da ap, hoac chua tung ap) -> can doc + ap.
    - up_to_date: Resolved/Done, fingerprint khop dung lan ap gan nhat -> bo qua.
    - rejected_needs_review: Status = Rejected NHUNG truoc do da tung ap (con
      trong applied_state) -> can ra REQ, go noi dung lien quan cau hoi nay.
    - not_actionable: New/Doing, hoac Rejected chua tung ap (khong can lam gi).
    """
    result: dict[str, list[dict]] = {
        "pending": [],
        "up_to_date": [],
        "rejected_needs_review": [],
        "not_actionable": [],
    }
    for r in rows:
        num = r["num"]
        status = r["status"]
        entry = applied_state.get(num)
        if status in ACTIONABLE_STATUS:
            current_hash = answer_fingerprint(r["a_jp"], r["a_vn"])
            if entry is not None and entry.get("answer_hash") == current_hash:
                result["up_to_date"].append(r)
            else:
                result["pending"].append(r)
        elif status == "Rejected":
            if entry is not None:
                result["rejected_needs_review"].append(r)
            else:
                result["not_actionable"].append(r)
        else:  # New, Doing, hoac rong/khong xac dinh
            result["not_actionable"].append(r)
    return result


# ------------------------------------------------------------------------ API


def fetch_qa_rows(ticket: str) -> tuple[list[dict], str, str]:
    """Doc Sheet Q&A that qua API. Tra ve (rows, spreadsheet_id, sheet_name)."""
    cfg = load_ticket_config(ticket)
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

    rng = f"'{sheet_name}'!A{DATA_START_ROW}:N500"
    values = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=cfg["spreadsheet_id"], range=rng)
        .execute()
        .get("values", [])
    )
    return parse_qa_rows(values), cfg["spreadsheet_id"], sheet_name


def cmd_status(ticket: str) -> int:
    rows, _, sheet_name = fetch_qa_rows(ticket)
    state = load_state(ticket)
    applied = state.get("qa_applied", {})
    buckets = classify_qa(rows, applied)

    print(f"{ticket}: doc {len(rows)} cau hoi tren tab '{sheet_name}'")
    print()
    if buckets["pending"]:
        print(f"CAN AP ({len(buckets['pending'])}):")
        for r in buckets["pending"]:
            reason = "chua tung ap" if r["num"] not in applied else "cau tra loi da sua sau lan ap truoc"
            print(f"  Q{r['num']} [{r['status']}] {r['screen_id']} — {reason}")
    else:
        print("CAN AP: khong co")
    print()
    if buckets["rejected_needs_review"]:
        print(f"REJECTED SAU KHI DA AP — CAN RA GO ({len(buckets['rejected_needs_review'])}):")
        for r in buckets["rejected_needs_review"]:
            applied_req = applied.get(r["num"], {}).get("req_ids")
            print(f"  Q{r['num']} {r['screen_id']} — da ap vao REQ {applied_req}, gio Rejected")
    print()
    print(f"DA AP, BO QUA: {len(buckets['up_to_date'])} cau")
    print(f"KHONG ACTIONABLE (New/Doing/Rejected chua ap): {len(buckets['not_actionable'])} cau")

    return 0 if not buckets["pending"] and not buckets["rejected_needs_review"] else 1


def cmd_mark(ticket: str, q_ids: list[str], req_ids: list[str]) -> int:
    import datetime

    rows, _, _ = fetch_qa_rows(ticket)
    by_num = {r["num"]: r for r in rows}

    missing = [q for q in q_ids if q not in by_num]
    if missing:
        print(f"[!] {ticket}: khong tim thay Q# {missing} tren Sheet — kiem tra lai so thu tu")
        return 1

    state = load_state(ticket)
    applied = state.setdefault("qa_applied", {})
    today = datetime.date.today().isoformat()
    for q in q_ids:
        r = by_num[q]
        applied[q] = {
            "req_ids": req_ids,
            "answer_hash": answer_fingerprint(r["a_jp"], r["a_vn"]),
            "applied_at": today,
        }
    save_state(ticket, state)
    print(f"{ticket}: da danh dau Q{{{', '.join(q_ids)}}} ap vao REQ{{{', '.join(req_ids)}}}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_status = sub.add_parser("status", help="Liet ke Q# can ap / da ap / can ra go")
    p_status.add_argument("ticket")

    p_mark = sub.add_parser("mark", help="Danh dau Q# da ap vao REQ# (sau khi ghi requirements.md xong)")
    p_mark.add_argument("ticket")
    p_mark.add_argument("--q", nargs="+", required=True, metavar="ID", help="Danh sach so thu tu Q (vd: 1 2 3)")
    p_mark.add_argument("--req", nargs="+", required=True, metavar="ID", help="Danh sach REQ id da ap vao")

    args = parser.parse_args()
    if args.cmd == "status":
        return cmd_status(args.ticket)
    return cmd_mark(args.ticket, args.q, args.req)


if __name__ == "__main__":
    raise SystemExit(main())
