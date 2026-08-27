#!/usr/bin/env python3
"""Sync requirements.md → Investigation tab 1.REQ with partial bold + JP（VN）."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent


def find_repo_root(start: Path) -> Path:
    for p in (start, *start.parents):
        if (p / "docs" / "tickets").is_dir():
            return p
    return start.parent


ROOT = find_repo_root(SCRIPTS)
sys.path.insert(0, str(SCRIPTS))

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]

# Longer phrases first. Skip if already followed by （
JP_VN: list[tuple[str, str]] = [
    ("失効後の休暇取得", "失効後の休暇取得（nghỉ sau khi thu hồi）"),
    ("失効後の使用（全体管理者のみ取得可能）", "失効後の使用（全体管理者のみ取得可能）（sử dụng sau thu hồi — chỉ Admin FP12 All）"),
    ("失効済の休暇を消化する申請が含まれています。このまま承認してよろしいですか？", "失効済の休暇を消化する申請が含まれています。このまま承認してよろしいですか？（Request có tiêu thụ quỹ đã thu hồi. Tiếp tục approve?）"),
    ("有効期限切れ（未失効）", "有効期限切れ（未失効）（hết hạn hiệu lực nhưng chưa 失効）"),
    ("申請中の休暇日数累計：〇日", "申請中の休暇日数累計：〇日（tổng ngày nghỉ đang request：〇 ngày）"),
    ("残日数は〇日", "残日数は〇日（số ngày còn lại：〇 ngày）"),
    ("直近の失効日数", "直近の失効日数（số ngày thu hồi gần nhất）"),
    ("有給取得日数", "有給取得日数（số ngày nghỉ có lương đã lấy）"),
    ("失効済残数", "失効済残数（quỹ còn lại đã thu hồi）"),
    ("失効設定", "失効設定（setting thu hồi）"),
    ("申請対象日", "申請対象日（ngày target date của request）"),
    ("所属管理者", "所属管理者（Admin FP12 Limited）"),
    ("有効期間中", "有効期間中（trong khoảng hiệu lực）"),
    ("有効期限前", "有効期限前（trước hạn hiệu lực）"),
    ("有効期限", "有効期限（hạn hiệu lực）"),
    ("代理申請", "代理申請（request hộ）"),
    ("申請種類", "申請種類（loại request）"),
    ("休暇残数", "休暇残数（quỹ còn lại）"),
    ("休暇履歴", "休暇履歴（lịch sử nghỉ）"),
    ("休暇管理", "休暇管理（quản lý nghỉ）"),
    ("休暇申請", "休暇申請（request nghỉ）"),
    ("休暇簿", "休暇簿（Dayoff Report）"),
    ("勤務管理簿", "勤務管理簿（Work Report）"),
    ("年間出勤簿", "年間出勤簿（Work Report theo năm）"),
    ("基本設定", "基本設定（setting cơ bản）"),
    ("非承認", "非承認（unapprove / hủy approve）"),
    ("却下", "却下（reject request）"),
    ("付与分", "付与分（quỹ cấp）"),
    ("失効済", "失効済（quỹ đã 失効）"),
    ("未失効", "未失効（chưa 失効）"),
    ("失効分", "失効分（phần quỹ đã thu hồi）"),
    ("失効後", "失効後（sau khi thu hồi）"),
    ("失効", "失効（Thu hồi）"),
    ("対象日", "対象日（Target date）"),
    ("基準日", "基準日（ngày tiêu chuẩn）"),
    ("操作｜備考", "操作｜備考（Thao tác｜Ghi chú）"),
    ("出勤簿", "出勤簿（sổ chấm công）"),
    ("打刻", "打刻（chấm công）"),
    ("承認", "承認（approve）"),
    ("備考", "備考（ghi chú）"),
    ("古い順", "古い順（cũ trước）"),
    ("有効", "有効（còn hiệu lực）"),
    ("基本", "基本（cơ bản）"),
    ("対応なし", "対応なし（không xử lý）"),
    ("増減日", "増減日（ngày tăng giảm）"),
    ("対象月区分", "対象月区分（phân loại tháng đối tượng）"),
    ("対象月", "対象月（tháng đối tượng）"),
    ("出力単位", "出力単位（đơn vị export）"),
    ("日付出力形式", "日付出力形式（định dạng ngày export）"),
    ("期間で1行", "期間で1行（một dòng theo khoảng）"),
    ("1日1行", "1日1行（một ngày một dòng）"),
    ("該当日", "該当日（Target date）"),
    ("申請日", "申請日（ngày request）"),
    ("有効期間", "有効期間（khoảng hiệu lực）"),
    ("失効日", "失効日（ngày thu hồi）"),
    ("増減（日）", "増減（日）（tăng giảm / ngày）"),
    ("付与", "付与（cấp quỹ）"),
    ("ダウンロード", "ダウンロード（download）"),
    (
        "対象月の判定基準を「該当日」または「増減日」から指定してください。",
        "対象月の判定基準を「該当日」または「増減日」から指定してください。（Chọn tiêu chí tháng đối tượng：Target date hoặc ngày tăng giảm.）",
    ),
    (
        "期間申請された場合、データの出力単位を「1日1行」または「期間で1行」から指定してください。",
        "期間申請された場合、データの出力単位を「1日1行」または「期間で1行」から指定してください。（Request theo khoảng ngày：chọn đơn vị export một ngày một dòng hoặc một dòng theo khoảng.）",
    ),
    (
        "日付の表示形式を「yyyy/mm/dd(曜日)」または「yyyy/mm/dd」から指定してください。",
        "日付の表示形式を「yyyy/mm/dd(曜日)」または「yyyy/mm/dd」から指定してください。（Chọn định dạng ngày：có/không kèm thứ trong tuần.）",
    ),
    ("期間申請", "期間申請（request theo khoảng ngày）"),
    ("期間で1行", "期間で1行（một dòng theo khoảng）"),
]

PRIORITY_ORDER = {"High": 0, "Normal": 1, "Low": 2}

def resolve_credential_paths() -> tuple[Path, Path]:
    """Prefer repo scripts/ then skill scripts/."""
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
                raise FileNotFoundError(f"Missing {credentials_path}")
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.parent.mkdir(parents=True, exist_ok=True)
        token_path.write_text(creds.to_json(), encoding="utf-8")
    return creds


def strip_inner_strong(html: str) -> str:
    parts = re.split(
        r"(<br><br><strong>Hiện tại:</strong>|<br><br><strong>Update:</strong>)",
        html,
        flags=re.I,
    )
    out: list[str] = []
    for i, p in enumerate(parts):
        if re.match(r"<br><br><strong>Hiện tại:</strong>", p, re.I):
            out.append("<br><br><strong>Hiện tại:</strong>")
        elif re.match(r"<br><br><strong>Update:</strong>", p, re.I):
            out.append("<br><br><strong>Update:</strong>")
        elif i == 0:
            m = re.match(r"^(<strong>.*?</strong>)", p, re.S)
            if m:
                out.append(m.group(1) + re.sub(r"</?strong>", "", p[m.end() :]))
            else:
                out.append(re.sub(r"</?strong>", "", p))
        else:
            out.append(re.sub(r"</?strong>", "", p))
    return "".join(out)


def strip_q_refs(text: str) -> str:
    text = re.sub(r"（Q\d+[^）]*）", "", text)
    text = re.sub(r"\(Q\d+[^)]*\)", "", text)
    text = re.sub(r"REQ#\d+", "REQ liên quan", text)
    return text


def apply_text_fixes(text: str) -> str:
    """Only fix legacy wording; do NOT auto-annotate JP — MD is master."""
    return text.replace("phê duyệt", "approve").replace("Phê duyệt", "Approve")


def html_to_plain(html: str) -> str:
    s = strip_inner_strong(html)
    s = re.sub(r"<strong>(.*?)</strong>", r"\1", s, flags=re.S)
    s = re.sub(r"<code>(.*?)</code>", r"\1", s, flags=re.S)
    s = re.sub(r"&nbsp;", " ", s)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = strip_q_refs(s.strip())
    return s


def notes_plain(html: str) -> str:
    if not html.strip():
        return ""
    s = re.sub(r"</?strong>", "", html)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    return apply_text_fixes(strip_q_refs(s.strip()))


def parse_rows(md_path: Path) -> list[dict]:
    text = md_path.read_text(encoding="utf-8")
    if "## 1. Requirements" in text:
        section = text.split("## 1. Requirements", 1)[1]
        section = section.split("## 2.", 1)[0]
    else:
        section = text
    rows = []
    for m in re.finditer(
        r"<tr>\s*<td[^>]*>(\d+)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*</tr>",
        section,
        re.S,
    ):
        rid, desc, pri, status, notes, date = m.groups()
        rows.append(
            {
                "id": rid.strip(),
                "desc_html": desc.strip(),
                "priority": pri.strip(),
                "status": status.strip(),
                "notes_html": notes.strip(),
                "date": date.strip(),
            }
        )
    rows.sort(key=lambda r: (PRIORITY_ORDER.get(r["priority"], 9), int(r["id"])))
    for i, r in enumerate(rows, 1):
        r["id"] = str(i)
    return rows


def rebuild_md_rows(md_path: Path, rows: list[dict]) -> None:
    text = md_path.read_text(encoding="utf-8")
    tbody_start = text.find("<tbody>")
    tbody_end = text.find("</tbody>")
    if tbody_start == -1:
        return

    def row_html(r: dict) -> str:
        desc = strip_q_refs(strip_inner_strong(r["desc_html"]))
        notes = notes_plain(r["notes_html"])
        notes_td = notes.replace("\n", "<br>") if notes else ""
        return (
            f'<tr>\n<td width="4%" style="width:4%; white-space:nowrap; vertical-align:middle">{r["id"]}</td>\n'
            f'<td width="58%" style="width:58%; vertical-align:middle">{desc}</td>\n'
            f'<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">{r["priority"]}</td>\n'
            f'<td width="10%" style="width:10%; white-space:nowrap; vertical-align:middle">{r["status"]}</td>\n'
            f'<td width="12%" style="width:12%; vertical-align:middle">{notes_td}</td>\n'
            f'<td width="8%" style="width:8%; white-space:nowrap; vertical-align:middle">{r["date"]}</td>\n</tr>'
        )

    # re-parse after fixing desc in place
    new_body = "\n".join(row_html(r) for r in rows)
    new_text = text[: tbody_start + len("<tbody>\n")] + new_body + "\n" + text[tbody_end:]
    md_path.write_text(new_text, encoding="utf-8")


def bold_runs(text: str) -> list[dict]:
    if not text:
        return [{"startIndex": 0, "format": {"bold": False}}]
    bold_ranges: list[tuple[int, int]] = []
    # Tieu de co the la NHIEU dong lien tiep khi 1 REQ anh huong nhieu man hinh
    # (vd "AT0001 ...\nAT0000 TOP") — BA review 2026-08-17 (#269855): code cu
    # chi bold den "\n" dau tien nen dong tieu de thu 2 tro di bi mat in dam
    # tren Sheet. Cac dong tieu de ket thuc o dong TRONG dau tien ("\n\n" tu
    # <br><br> truoc "Hien tai:"), con "\n" don le la ranh gioi GIUA cac dong
    # tieu de (tu <br>) nen phai tim "\n\n" truoc, chi fallback ve "\n" don
    # khi khong co dong trong (vd REQ khong co phan Hien tai/Update).
    title_end = text.find("\n\n")
    if title_end < 0:
        title_end = text.find("\n")
    bold_ranges.append((0, title_end if title_end >= 0 else len(text)))
    for label in ("Hiện tại:", "Update:"):
        start = 0
        while True:
            idx = text.find(label, start)
            if idx < 0:
                break
            bold_ranges.append((idx, idx + len(label)))
            start = idx + len(label)
    boundaries: dict[int, bool] = {0: False}
    for s, e in bold_ranges:
        if s < len(text):
            boundaries[s] = True
        if e < len(text):
            boundaries[e] = False
    return [{"startIndex": pos, "format": {"bold": boundaries[pos]}} for pos in sorted(boundaries) if pos < len(text)]


# ---------------------------------------------------------------- Update column
# Convention: references/investigation-req-sync.md §3 (chốt BA 2026-08-20 —
# model "track changes", thay cho bản full-spec-luôn-đen-trừ-phần-thêm 08-19):
#   REQ KHÔNG đổi 1 chữ nào so với lượt trước → ô ghi đúng chuỗi "Giữ nguyên",
#   chữ đen. Đây là tín hiệu cho BA/JP: "nội dung Description bên trái là bản
#   đúng, không có gì thay đổi".
#   REQ CÓ đổi (thêm/xoá/sửa) → ghi lại TOÀN BỘ nội dung CŨ làm khung, rồi:
#     - Đoạn bị XOÁ khỏi bản cũ  → giữ nguyên trong ô, gạch ngang + tô XANH.
#     - Đoạn được THÊM MỚI       → chèn vào đúng vị trí, tô XANH (không gạch).
#     - Đoạn bị SỬA (thay nội dung) → dòng cũ gạch+xanh, ngay sau là dòng mới
#       tô xanh (không gạch) — cả hai cùng hiển thị để so sánh trực tiếp.
#     - Đoạn không đổi           → chữ đen bình thường.
#   Không trích dẫn Q# trong ô này — chỉ ghi nội dung spec thuần.
#   Mỗi lượt Mode B có REQ đổi → thêm MỘT cột mới bên phải; cột cũ giữ nguyên.

KEEP_TEXT = "Giữ nguyên"
# RGB 0,0,255 theo investigation-req-sync.md §3
BLUE = {"red": 0.0, "green": 0.0, "blue": 1.0}


def _runs_from_spans(spans: list[tuple[int, int, str]], length: int) -> list[dict]:
    """spans = [(start, end, kind)] với kind ∈ {'old','new'}; phần còn lại chữ đen.

    'old' (đoạn bị xoá/bị thay) → gạch ngang + xanh. 'new' (đoạn thêm/sửa) → xanh, không gạch.

    Không set "bold" ở đây (kể cả False) — layer này chỉ lo màu/gạch; bold do
    layer bold_runs() quyết định khi merge_runs() hợp hai layer, nếu set cứng
    "bold": False ở đây sẽ đè mất bold tiêu đề khi title trùng vùng đổi màu.
    """
    marks: dict[int, dict] = {0: {}}
    for start, end, kind in spans:
        if start >= length:
            continue
        marks[start] = (
            {"strikethrough": True, "foregroundColor": BLUE} if kind == "old" else {"foregroundColor": BLUE}
        )
        if end < length:
            marks.setdefault(end, {})
    return [{"startIndex": i, "format": marks[i]} for i in sorted(marks) if i < length]


def diff_cell_content(old: str, new: str) -> tuple[str, list[dict]] | None:
    """So 2 bản Description theo dòng → (text đầy đủ có đánh dấu, textFormatRuns).

    Trả None nếu old == new hệt nhau (caller ghi "Giữ nguyên"). Khác đi thì trả
    về text là TOÀN BỘ ngữ cảnh (dòng không đổi + dòng cũ bị xoá/thay còn lại,
    gạch+xanh + dòng mới thêm/thay, xanh) — không phải chỉ phần delta.
    """
    import difflib

    old_lines = old.splitlines()
    new_lines = new.splitlines()
    if old_lines == new_lines:
        return None

    out: list[tuple[str, str]] = []  # (line, kind) kind in {'eq','old','new'}
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, old_lines, new_lines).get_opcodes():
        if tag == "equal":
            out.extend((l, "eq") for l in new_lines[j1:j2])
        elif tag == "delete":
            out.extend((l, "old") for l in old_lines[i1:i2])
        elif tag == "insert":
            out.extend((l, "new") for l in new_lines[j1:j2])
        elif tag == "replace":
            out.extend((l, "old") for l in old_lines[i1:i2])
            out.extend((l, "new") for l in new_lines[j1:j2])

    text = "\n".join(l for l, _ in out)
    spans: list[tuple[int, int, str]] = []
    pos = 0
    for line, kind in out:
        if kind != "eq":
            spans.append((pos, pos + len(line), kind))
        pos += len(line) + 1
    return text, _runs_from_spans(spans, len(text))


def merge_runs(*layers: list[dict], length: int) -> list[dict]:
    """Hợp nhiều lớp textFormatRuns (vd bold-layer + màu/gạch-layer) thành 1
    danh sách runs — mỗi vị trí lấy hợp (union) format của tất cả các lớp.

    Cần vì `bold_runs()` (tiêu đề/Hiện tại:/Update:) và các span màu/gạch của
    diff_cell_content() là hai lớp độc lập; Sheets textFormatRuns chỉ nhận
    MỘT danh sách runs cho toàn ô, nên phải merge trước khi ghi — thiếu bước
    này thì cột Update mất hết bold (BA review 2026-08-20, #273663).
    """
    if length <= 0:
        return [{"startIndex": 0, "format": {}}]
    boundaries = sorted({r["startIndex"] for layer in layers for r in layer} | {0})

    def value_at(layer: list[dict], pos: int) -> dict:
        val: dict = {}
        for r in layer:
            if r["startIndex"] <= pos:
                val = r["format"]
            else:
                break
        return val

    merged: list[dict] = []
    prev: dict | None = None
    for b in boundaries:
        if b >= length:
            break
        combined: dict = {}
        for layer in layers:
            combined.update(value_at(layer, b))
        if combined != prev:
            merged.append({"startIndex": b, "format": combined})
            prev = combined
    return merged


def update_cell(old: str | None, new: str) -> dict:
    """Ô cột Update: "Giữ nguyên" nếu không đổi; track-changes đầy đủ nếu có đổi.

    Luôn bold tiêu đề màn / `Hiện tại:` / `Update:` giống cột Description —
    merge_runs() hợp lớp bold_runs() với lớp màu/gạch của diff.
    """
    if not new:
        return {"userEnteredValue": {"stringValue": ""}}
    if old is None:
        # REQ mới xuất hiện ở lượt này — toàn bộ nội dung là mới
        color_layer = [{"startIndex": 0, "format": {"foregroundColor": BLUE}}]
        runs = merge_runs(bold_runs(new), color_layer, length=len(new))
        return {
            "userEnteredValue": {"stringValue": new},
            "textFormatRuns": runs,
            "userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "MIDDLE"},
        }
    d = diff_cell_content(old, new)
    if d is None:
        return {
            "userEnteredValue": {"stringValue": KEEP_TEXT},
            "textFormatRuns": [{"startIndex": 0, "format": {"bold": False}}],
            "userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "MIDDLE"},
        }
    text, color_runs = d
    runs = merge_runs(bold_runs(text), color_runs, length=len(text))
    return {
        "userEnteredValue": {"stringValue": text},
        "textFormatRuns": runs,
        "userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "MIDDLE"},
    }


# ------------------------------------------------------------------ skill state


def state_path(ticket: str) -> Path:
    return ROOT / "docs" / "tickets" / ticket / ".skill-state.json"


def load_state(ticket: str) -> dict:
    p = state_path(ticket)
    if p.exists():
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_state(ticket: str, state: dict) -> None:
    p = state_path(ticket)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def snapshot_of(rows: list[dict], prev_snapshot: dict | None = None) -> dict[str, dict]:
    """Bản chụp Description + trạng thái "đã chốt" theo REQ id — mốc so delta lượt sau.

    `locked` = REQ đã từng đạt Status Approved (tại lượt này hoặc lượt trước).
    REQ **chưa từng Approved** (còn In Progress, đang hoàn thiện draft lần đầu
    qua Q&A) thì sửa Description bao nhiêu cũng không tính là "thay đổi sau khi
    chốt" — không cần cột Update, không cần --allow-req. Chỉ khi REQ đã Approved
    rồi mà sau đó Description đổi tiếp thì mới coi là delta cần theo dõi (chốt
    BA 2026-08-21).
    """
    prev_snapshot = prev_snapshot or {}
    out: dict[str, dict] = {}
    for r in rows:
        prev_entry = prev_snapshot.get(r["id"])
        prev_locked = snapshot_locked(prev_entry) if prev_entry is not None else False
        out[r["id"]] = {
            "desc": html_to_plain(r["desc_html"]),
            "locked": prev_locked or r.get("status") == "Approved",
        }
    return out


def snapshot_desc(entry) -> str:
    """Doc phan Description tu 1 entry snapshot — tuong thich ca format cu (str)."""
    return entry["desc"] if isinstance(entry, dict) else entry


def snapshot_locked(entry) -> bool:
    """True neu REQ nay da tung Approved (chot) tinh den luot sync truoc.

    Entry format cu (chuoi thuan, truoc khi co tinh nang nay) -> KHONG suy ra
    la da chot (tra False). snapshot_of() se tu tinh lai dung gia tri thuc te
    ngay lan sync ke tiep bang cach OR voi Status hien tai trong .md — voi
    ticket da Approved tu truoc (status hien tai = Approved) ket qua van la
    True dung nhu ky vong; voi ticket con In Progress (#269855) se dung la
    False, khong bi coi nham la da chot (BA review 2026-08-21).
    """
    if isinstance(entry, dict):
        return bool(entry.get("locked", False))
    return False


def md_fingerprint(md_path: Path) -> str:
    import hashlib

    return hashlib.sha256(md_path.read_bytes()).hexdigest()[:16]


def check_manual_edit(ticket: str, md_path: Path, state: dict) -> str | None:
    """None = an toàn. Ngược lại trả mô tả để caller hỏi BA.

    So hash hiện tại với hash lúc SKILL ghi lần cuối. Nếu BA đã xác nhận
    (ba_ack.hash) thì im lặng — không hỏi lại.
    """
    current = md_fingerprint(md_path)
    last = state.get("requirements_md_hash")
    if last is None or current == last:
        return None
    ack = (state.get("ba_ack") or {}).get("hash")
    if ack == current:
        return None
    return (
        f"requirements.md của #{ticket} đã đổi so với bản SKILL ghi lần cuối "
        f"({last} → {current}). BA sửa tay?"
    )


# ------------------------------------------------------ Sheet-side drift guard
# Sự cố #273969 (2026-08-25): sync báo "khớp hoàn toàn" ngay sau khi ghi (verify
# đọc thẳng Google Sheets API, không cache — đúng tại thời điểm đó), nhưng vài
# phút sau Sheet lại chứa nội dung KHÁC cả .md cũ lẫn .md mới (thêm dấu ":" +
# 2 dòng trống chưa từng xuất hiện ở bất kỳ bản .md nào từng ghi) — không phải
# lỗi convert HTML→plain (đã trace sạch), mà do Investigation Sheet là file
# DÙNG CHUNG (BA/Dev/phía Nhật đều có quyền sửa) — ai đó sửa trực tiếp trên
# Sheet giữa 2 lần sync, bị lần sync sau âm thầm ghi đè, không ai được cảnh báo.
#
# check_manual_edit() ở trên chỉ bắt được .md bị sửa tay — không có gì tương
# đương phía Sheet. Hai hàm dưới đây thêm guard đối xứng: fingerprint nội dung
# Description trên Sheet ngay sau mỗi lần sync thành công; lần sync SAU đọc lại
# Sheet, nếu fingerprint hiện tại khác fingerprint đã lưu (và không phải do
# chính .md đổi — .md đổi thì dĩ nhiên Sheet sẽ khác bản cũ, đó là mong đợi)
# → nghĩa là có ai/gì đó đã ghi lên Sheet ngoài quy trình skill, cần hỏi BA
# trước khi ghi đè, giống hệt cơ chế check_manual_edit().


def sheet_desc_fingerprint(descriptions: list[str]) -> str:
    import hashlib

    joined = "␟".join(d.strip() for d in descriptions)  # separator ky tu hiem, tranh dung dep voi noi dung that
    return hashlib.sha256(joined.encode("utf-8")).hexdigest()[:16]


def read_sheet_descriptions(service, spreadsheet_id: str, sheet_name: str, n_rows: int, start_row: int = 5) -> list[str]:
    if n_rows <= 0:
        return []
    rng = f"'{sheet_name}'!D{start_row}:D{start_row + n_rows - 1}"
    values = service.spreadsheets().values().get(spreadsheetId=spreadsheet_id, range=rng).execute().get("values", [])
    return [(v[0] if v else "") for v in values]


def check_sheet_drift(
    service, spreadsheet_id: str, sheet_name: str, rows: list[dict], state: dict
) -> str | None:
    """None = an toàn (chưa từng lưu fingerprint, hoặc Sheet đúng như lần sync trước).

    Ngược lại trả mô tả để caller hỏi BA trước khi ghi đè — Sheet đã bị sửa
    NGOÀI quy trình skill (trực tiếp trên Google Sheets UI) kể từ lần sync
    thành công gần nhất.
    """
    last = state.get("last_synced_sheet_hash")
    if last is None:
        return None  # ticket cu chua co fingerprint (truoc khi them guard nay) — bo qua, khong bao loi cu
    current_sheet = sheet_desc_fingerprint(read_sheet_descriptions(service, spreadsheet_id, sheet_name, len(rows)))
    if current_sheet == last:
        return None
    ack = (state.get("sheet_ack") or {}).get("hash")
    if ack == current_sheet:
        return None
    return (
        "Sheet 1.REQ đã bị sửa trực tiếp (không qua requirements.md) kể từ lần sync trước — "
        "có thể mất nội dung ai đó vừa sửa nếu ghi đè ngay."
    )


def export_rows_json(md_path: Path, out_path: Path) -> list[dict]:
    rows = parse_rows(md_path)
    payload = []
    for r in rows:
        payload.append(
            {
                "id": r["id"],
                "desc": html_to_plain(r["desc_html"]),
                "priority": r["priority"],
                "status": r["status"],
                "notes": notes_plain(r["notes_html"]),
                "date": r["date"],
                "bold_runs": bold_runs(html_to_plain(r["desc_html"])),
            }
        )
    out_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return payload


def extract_url(html: str) -> str:
    m = re.search(r'href=["\']([^"\']+)["\']', html, re.I)
    if m:
        return m.group(1).strip()
    return re.sub(r"<[^>]+>", "", html).strip()


def extract_link_label(html: str) -> str:
    """Anchor text bên trong <a>...</a> — dùng làm hiển thị ngắn cho HYPERLINK().

    Fallback về URL nếu không có <a> hoặc anchor text rỗng (BA lỡ dán URL trần).
    """
    m = re.search(r"<a\b[^>]*>(.*?)</a>", html, re.I | re.S)
    if m:
        text = re.sub(r"<[^>]+>", "", m.group(1)).strip()
        if text:
            return text
    return extract_url(html)


def parse_ref_rows(md_path: Path) -> list[dict]:
    """Doc bang '## 2. Reference Documents'.

    BA review 2026-08-17 (#269855): thu tu cot 記入日/Ghi chú KHONG nhat quan
    giua cac ticket — #272614 la # | URL | 備考/Notes | 記入日, con #269855/
    #273969 lai la # | URL | 記入日 | Ghi chú. Code cu gia dinh vi tri co dinh
    nen dung cho ticket nay thi sai ticket kia (Sheet hien Notes/Ngay dien
    nguoc). Fix: doc header <th> that de xac dinh dung cot, khong doan vi tri.
    """
    text = md_path.read_text(encoding="utf-8")
    marker = "## 2. Reference Documents"
    if marker not in text:
        return []
    section = text.split(marker, 1)[1]
    table_m = re.search(r"<table[\s\S]*?</table>", section)
    if not table_m:
        return []
    table = table_m.group(0)

    header_cells: list[str] = []
    thead_m = re.search(r"<thead>(.*?)</thead>", table, re.S)
    if thead_m:
        header_cells = [
            re.sub(r"<[^>]+>", "", h).strip()
            for h in re.findall(r"<th[^>]*>(.*?)</th>", thead_m.group(1), re.S)
        ]

    def find_col(keywords: tuple[str, ...], default: int) -> int:
        for i, h in enumerate(header_cells):
            if any(k in h for k in keywords):
                return i
        return default

    # Fallback (thieu <thead>) ve thu tu # | URL | Ghi chú | 記入日 — dinh dang cu nhat.
    notes_idx = find_col(("備考", "Ghi chú", "Notes"), 2)
    date_idx = find_col(("記入日",), 3)

    tbody_m = re.search(r"<tbody>(.*?)</tbody>", table, re.S)
    if not tbody_m:
        return []
    rows: list[dict] = []
    for m in re.finditer(r"<tr>(.*?)</tr>", tbody_m.group(1), re.S):
        tds = re.findall(r"<td[^>]*>(.*?)</td>", m.group(1), re.S)
        if len(tds) < 2:
            continue
        rid = re.sub(r"<[^>]+>", "", tds[0]).strip()
        url_html = tds[1].strip()
        url = extract_url(url_html)
        if not url:
            continue
        label = extract_link_label(url_html)
        date_html = tds[date_idx] if date_idx < len(tds) else ""
        notes_html = tds[notes_idx] if notes_idx < len(tds) else ""
        date = re.sub(r"<[^>]+>", "", date_html).strip()
        notes = re.sub(r"</?strong>", "", notes_html)
        notes = re.sub(r"<[^>]+>", "", notes).strip()
        rows.append({"id": rid, "url": url, "label": label, "notes": notes, "date": date})
    return rows


def find_ref_data_start_row(service, spreadsheet_id: str, sheet_name: str) -> int:
    col_b = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=spreadsheet_id, range=f"'{sheet_name}'!B1:B200")
        .execute()
        .get("values", [])
    )
    for i, row in enumerate(col_b):
        if row and str(row[0]).strip() == "2. Reference Documents":
            return i + 3
    raise ValueError(f"Section '2. Reference Documents' not found in {sheet_name!r}")


def read_req_header(service, spreadsheet_id: str, sheet_name: str) -> list[str]:
    row = (
        service.spreadsheets()
        .values()
        .get(spreadsheetId=spreadsheet_id, range=f"'{sheet_name}'!C4:Z4")
        .execute()
        .get("values", [[]])
    )
    return [str(c).strip() for c in (row[0] if row else [])]


def is_update_header(h: str) -> bool:
    return h.startswith("Update") or h.startswith("更新")


def detect_req_layout(headers: list[str]) -> dict:
    """Detect column layout from header row 4 (columns C+).

    Layout: C=ID, D=Description, [Update yyyy/mm/dd ...], Priority, Status, Notes, Date.
    Update columns sit AFTER ID+Description, so counting must start at index 2 —
    counting from index 0 always broke on "ID" and reported 0 update columns,
    which then misaligned every column right of Description.
    """
    update_count = 0
    for h in headers[2:]:
        if is_update_header(h):
            update_count += 1
        else:
            break
    total = len(headers)
    if total == 0:
        total = 6
    return {
        "update_col_count": update_count,
        "total_cols": total,
        "update_headers": [h for h in headers[2 : 2 + update_count]],
    }


def plain_cell(text: str = "", wrap: bool = False, bold: bool = False) -> dict:
    fmt: dict = {"textFormat": {"bold": bold}, "verticalAlignment": "MIDDLE"}
    if wrap:
        fmt["wrapStrategy"] = "WRAP"
    cell: dict = {"userEnteredFormat": fmt}
    if text:
        cell["userEnteredValue"] = {"stringValue": text}
    return cell


def _escape_formula_string(s: str) -> str:
    return s.replace('"', '""')


def hyperlink_cell(url: str, label: str, wrap: bool = False) -> dict:
    """Ô HYPERLINK() thật (xanh, click được) thay vì chuỗi URL trần.

    label = anchor text từ .md (vd. "Design Figma AT0073") — hiển thị ngắn
    kiểu "button" thay vì URL dài; url vẫn nguyên vẹn trong formula.
    """
    fmt: dict = {"textFormat": {"bold": False}, "verticalAlignment": "MIDDLE"}
    if wrap:
        fmt["wrapStrategy"] = "WRAP"
    formula = f'=HYPERLINK("{_escape_formula_string(url)}", "{_escape_formula_string(label)}")'
    return {"userEnteredValue": {"formulaValue": formula}, "userEnteredFormat": fmt}


RED = {"red": 1.0, "green": 0.0, "blue": 0.0}


def priority_cell(priority: str) -> dict:
    """Priority High → chữ đỏ; Normal/Low → mặc định (đen)."""
    fmt: dict = {"textFormat": {"bold": False}, "verticalAlignment": "MIDDLE"}
    if priority == "High":
        fmt["textFormat"]["foregroundColor"] = RED
    cell: dict = {"userEnteredFormat": fmt}
    if priority:
        cell["userEnteredValue"] = {"stringValue": priority}
    return cell


def desc_cell(desc: str) -> dict:
    return {
        "userEnteredValue": {"stringValue": desc},
        "textFormatRuns": bold_runs(desc),
        "userEnteredFormat": {"wrapStrategy": "WRAP", "verticalAlignment": "MIDDLE"},
    }


def build_req_head_values(r: dict) -> list[dict]:
    """Cột C–D: ID + Description."""
    return [plain_cell(r["id"]), desc_cell(html_to_plain(r["desc_html"]))]


def build_req_tail_values(r: dict) -> list[dict]:
    """3 cột sau Priority: Status, Notes, Date. Priority tách riêng — xem priority_cell()."""
    notes = notes_plain(r["notes_html"])
    return [
        plain_cell(r["status"]),
        plain_cell(notes, wrap=True) if notes else plain_cell(),
        plain_cell(r["date"]),
    ]


def append_split_row_requests(
    requests: list[dict],
    sheet_id: int,
    row_idx: int,
    head: list[dict],
    priority: dict,
    tail: list[dict],
    update_col_count: int,
) -> None:
    """Ghi head (C–D), Priority, và tail (Status/Notes/Date) thành 3 range riêng.

    Bỏ qua hoàn toàn vùng cột Update ở giữa → nội dung + format các cột
    Update cũ được giữ nguyên (trước đây bị ghi ô rỗng đè lên).

    Priority tách field mask riêng (rộng hơn, có textFormat.foregroundColor
    để tô đỏ High) — KHÔNG áp mask rộng đó cho head/tail, tránh xoá format
    tay BA đặt ở các cột khác (Description, Notes...).
    """
    narrow_fields = "userEnteredValue,textFormatRuns,userEnteredFormat(wrapStrategy,verticalAlignment,textFormat.bold)"
    priority_fields = (
        "userEnteredValue,textFormatRuns,"
        "userEnteredFormat(wrapStrategy,verticalAlignment,textFormat.bold,textFormat.foregroundColor)"
    )
    tail_start = 4 + update_col_count
    ranges = [
        (2, head, narrow_fields),
        (tail_start, [priority], priority_fields),
        (tail_start + 1, tail, narrow_fields),
    ]
    for start, values, fields in ranges:
        requests.append(
            {
                "updateCells": {
                    "range": {
                        "sheetId": sheet_id,
                        "startRowIndex": row_idx,
                        "endRowIndex": row_idx + 1,
                        "startColumnIndex": start,
                        "endColumnIndex": start + len(values),
                    },
                    "rows": [{"values": values}],
                    "fields": fields,
                }
            }
        )


def build_ref_row_values(ref: dict | None, layout: dict) -> list[dict]:
    total = layout["total_cols"]
    if not ref:
        return [plain_cell() for _ in range(total)]
    values = [plain_cell(ref["id"]), hyperlink_cell(ref["url"], ref.get("label") or ref["url"], wrap=True)]
    values.extend(plain_cell() for _ in range(layout["update_col_count"]))
    values.extend(
        [
            plain_cell(),
            plain_cell(),
            plain_cell(ref["notes"], wrap=True) if ref.get("notes") else plain_cell(),
            plain_cell(ref.get("date", "")),
        ]
    )
    return values[:total]


def append_ref_sync_requests(
    requests: list[dict],
    sheet_id: int,
    data_start_row: int,
    ref_rows: list[dict],
    layout: dict,
    max_slots: int = 5,
) -> None:
    slots: list[dict | None] = list(ref_rows[:max_slots])
    while len(slots) < max_slots:
        slots.append(None)
    end_col = 2 + layout["total_cols"]
    for i, ref in enumerate(slots):
        requests.append(
            {
                "updateCells": {
                    "range": {
                        "sheetId": sheet_id,
                        "startRowIndex": data_start_row + i,
                        "endRowIndex": data_start_row + i + 1,
                        "startColumnIndex": 2,
                        "endColumnIndex": end_col,
                    },
                    "rows": [{"values": build_ref_row_values(ref, layout)}],
                    "fields": "userEnteredValue,textFormatRuns,userEnteredFormat(wrapStrategy,verticalAlignment,textFormat.bold)",
                }
            }
        )


def append_new_update_column_requests(
    requests: list[dict],
    sheet_id: int,
    rows: list[dict],
    layout: dict,
    prev_snapshot: dict[str, str],
    header: str,
    start_row: int = 5,
    desc_width: int = 536,
) -> None:
    """Chèn MỘT cột Update mới bên phải vùng Update hiện có, rồi điền từng hàng REQ.

    Cột cũ không bị đụng tới. Hàng không đổi → "Giữ nguyên"; hàng đổi → viết
    lại toàn bộ ngữ cảnh, đoạn xoá/sửa gạch+xanh, đoạn thêm/sửa mới màu xanh.
    """
    col = 4 + layout["update_col_count"]  # C=2, D=3 → vùng Update bắt đầu ở 4
    requests.append(
        {
            "insertDimension": {
                "range": {
                    "sheetId": sheet_id,
                    "dimension": "COLUMNS",
                    "startIndex": col,
                    "endIndex": col + 1,
                },
                "inheritFromBefore": layout["update_col_count"] > 0,
            }
        }
    )
    # Cot vua chen mac dinh 100px — rong bang cot Description de doc du spec.
    requests.append(
        {
            "updateDimensionProperties": {
                "range": {"sheetId": sheet_id, "dimension": "COLUMNS", "startIndex": col, "endIndex": col + 1},
                "properties": {"pixelSize": desc_width},
                "fields": "pixelSize",
            }
        }
    )
    # Header cot Update phai bold giong cac header khac tren hang 4 (BA review
    # 2026-08-21, #273663) — plain_cell mac dinh bold=False, phai truyen ro.
    cells = [{"values": [plain_cell(header, bold=True)]}]
    for r in rows:
        entry = prev_snapshot.get(r["id"])
        if entry is not None and not snapshot_locked(entry):
            # REQ chua tung Approved — con la ban draft dang hoan thien lan
            # dau qua Q&A, khong phai "sua sau khi chot" -> de trong o Update,
            # khong ghi "Giu nguyen" (se sai vi noi dung THUC SU co doi) va
            # khong chay track-changes (chua co "ban chot" nao de so sanh).
            cells.append({"values": [plain_cell()]})
        else:
            old_desc = snapshot_desc(entry) if entry is not None else None
            cells.append({"values": [update_cell(old_desc, html_to_plain(r["desc_html"]))]})
    requests.append(
        {
            "updateCells": {
                "range": {
                    "sheetId": sheet_id,
                    "startRowIndex": 3,  # hàng 4 = header
                    "endRowIndex": 3 + len(cells),
                    "startColumnIndex": col,
                    "endColumnIndex": col + 1,
                },
                "rows": cells,
                # insertDimension (inheritFromBefore=False) ke thua format VA
                # dataValidation tu cot lien sau (Priority — mau do cho High +
                # dropdown ONE_OF_LIST High/Normal/Low) khi chen cot moi; phai
                # liet ke ro textFormat.foregroundColor + dataValidation trong
                # field mask (khong dat gia tri) thi moi xoa duoc ca mau va
                # dropdown ke thua sai do — cot Update phai la o text thuong,
                # khong phai pulldown (BA review 2026-08-20, #273663).
                "fields": (
                    "userEnteredValue,textFormatRuns,dataValidation,"
                    "userEnteredFormat(wrapStrategy,verticalAlignment,textFormat.bold,textFormat.foregroundColor)"
                ),
            }
        }
    )
    # cột vừa chèn tính vào layout để tail dịch sang phải đúng chỗ
    layout["update_col_count"] += 1
    layout["total_cols"] += 1


def next_update_header(existing: list[str], today: str) -> str:
    base = f"Update {today}"
    if base not in existing:
        return base
    n = 2
    while f"{base} ({n})" in existing:
        n += 1
    return f"{base} ({n})"


def append_blank_surplus_requests(
    requests: list[dict],
    sheet_id: int,
    start_row: int,
    filled_count: int,
    layout: dict,
    end_col: int,
) -> None:
    """Xoa Description/Priority/Status/Notes/Date cua cac dong REQ template
    chua dung (khi ticket giam so REQ so voi lan sync truoc), nhung GIU LAI
    cot ID (cot C) — BA review 2026-08-17 (#269855): ban cu xoa ca cot ID
    (startColumnIndex=2) khien Sheet mat het so thu tu 3..8, chi con dong 9
    tro di (nam ngoai vong lap 8 dong nay) la con so. Bat dau xoa tu cot D
    (index 3) de BA van thay so thu tu san sang dien REQ moi vao.
    """
    for j in range(filled_count, 8):
        row_idx = start_row - 1 + j
        requests.append(
            {
                "updateCells": {
                    "range": {
                        "sheetId": sheet_id,
                        "startRowIndex": row_idx,
                        "endRowIndex": row_idx + 1,
                        "startColumnIndex": 3,
                        "endColumnIndex": end_col,
                    },
                    "rows": [{"values": [plain_cell() for _ in range(layout["total_cols"] - 1)]}],
                    "fields": "userEnteredValue,userEnteredFormat(wrapStrategy,verticalAlignment,textFormat.bold)",
                }
            }
        )


def sync_sheet(
    spreadsheet_id: str,
    rows: list[dict],
    ref_rows: list[dict] | None = None,
    start_row: int = 5,
    sheet_name: str = "1.REQ",
    new_update_column: str | None = None,
    prev_snapshot: dict[str, str] | None = None,
) -> None:
    from googleapiclient.discovery import build

    cred_path, token_path = resolve_credential_paths()
    creds = get_credentials(cred_path, token_path)
    service = build("sheets", "v4", credentials=creds)
    sheet_id = resolve_sheet_id(service, spreadsheet_id, sheet_name)
    layout = detect_req_layout(read_req_header(service, spreadsheet_id, sheet_name))

    requests: list[dict] = []

    # Cột Update mới phải chèn TRƯỚC mọi lần ghi, để index cột tail đúng sau khi dịch
    if new_update_column:
        # insertDimension mac dinh tao cot 100px — qua hep de doc full spec.
        # Lay do rong cot D (Description, index 3) de cot Update moi rong bang
        # (BA review 2026-08-20, #273663: cot Update bi thu nho con 100px).
        desc_width = (
            service.spreadsheets()
            .get(spreadsheetId=spreadsheet_id, ranges=[f"'{sheet_name}'!D1"], fields="sheets(data(columnMetadata))")
            .execute()["sheets"][0]["data"][0]["columnMetadata"][0]
            .get("pixelSize", 536)
        )
        append_new_update_column_requests(
            requests, sheet_id, rows, layout, prev_snapshot or {}, new_update_column, start_row, desc_width
        )

    end_col = 2 + layout["total_cols"]

    # Clear row 3 (no master link on Sheet — master stays in repo only)
    requests.append(
        {
            "updateCells": {
                "range": {
                    "sheetId": sheet_id,
                    "startRowIndex": 2,
                    "endRowIndex": 3,
                    "startColumnIndex": 2,
                    "endColumnIndex": end_col,
                },
                "rows": [{"values": [plain_cell() for _ in range(layout["total_cols"])]}],
                "fields": "userEnteredValue,userEnteredFormat(wrapStrategy,verticalAlignment,textFormat.bold)",
            }
        }
    )

    for i, r in enumerate(rows):
        append_split_row_requests(
            requests,
            sheet_id,
            start_row - 1 + i,
            build_req_head_values(r),
            priority_cell(r["priority"]),
            build_req_tail_values(r),
            layout["update_col_count"],
        )

    append_blank_surplus_requests(requests, sheet_id, start_row, len(rows), layout, end_col)

    if ref_rows is not None:
        try:
            ref_start = find_ref_data_start_row(service, spreadsheet_id, sheet_name)
            append_ref_sync_requests(requests, sheet_id, ref_start, ref_rows, layout)
        except ValueError:
            pass

    service.spreadsheets().batchUpdate(
        spreadsheetId=spreadsheet_id,
        body={"requests": requests},
    ).execute()


def has_any_change(rows: list[dict], prev_snapshot: dict[str, dict]) -> bool:
    """True neu co it nhat 1 REQ moi, hoac 1 REQ **da tung Approved** (locked)
    ma Description doi so voi snapshot truoc.

    REQ chua tung Approved (con In Progress, dang hoan thien draft lan dau qua
    Q&A) sua Description bao nhieu cung KHONG tinh la "thay doi" o day — do la
    hoan thien ban dau, khong phai sua sau khi chot (chot BA 2026-08-21). Dung
    de quyet dinh co tao cot Update moi khong (§3.2 investigation-req-sync.md).
    """
    for r in rows:
        entry = prev_snapshot.get(r["id"])
        if entry is None:
            return True
        if snapshot_locked(entry) and html_to_plain(r["desc_html"]) != snapshot_desc(entry):
            return True
    return False


def detect_out_of_scope_changes(
    rows: list[dict], prev_snapshot: dict[str, dict], allowed_ids: set[str]
) -> list[str]:
    """Trả về list REQ id **đã từng Approved (locked)** có Description đổi so
    với snapshot lượt trước NHƯNG không nằm trong `allowed_ids` (REQ đang
    thuộc phạm vi Q&A Mode B lần này).

    Guard tự động cho rule "Mode B chỉ sửa REQ đang có Q&A áp dụng, KHÔNG động
    REQ khác" — trước đây rule này chỉ nằm trong SKILL.md (văn bản, không có gì
    chặn nếu agent quên/suy luận sai), dẫn tới sự cố #273663 FC-07: chạy
    find & replace đổi thuật ngữ hàng loạt, sửa nhầm Description của REQ#1～#6
    không liên quan Q&A đang áp dụng. REQ mới xuất hiện (không có trong
    snapshot) hoặc REQ chưa từng Approved (còn hoàn thiện draft lần đầu) không
    tính là vi phạm — guard chỉ áp dụng cho REQ **đã chốt** rồi mới đổi tiếp.
    """
    violations = []
    for r in rows:
        rid = r["id"]
        entry = prev_snapshot.get(rid)
        if entry is None or not snapshot_locked(entry):
            continue
        if html_to_plain(r["desc_html"]) != snapshot_desc(entry) and rid not in allowed_ids:
            violations.append(rid)
    return violations


def resolve_sheet_id(service, spreadsheet_id: str, sheet_name: str = "1.REQ") -> int:
    meta = service.spreadsheets().get(spreadsheetId=spreadsheet_id, fields="sheets.properties").execute()
    for sh in meta.get("sheets", []):
        props = sh.get("properties", {})
        if props.get("title") == sheet_name:
            return int(props["sheetId"])
    raise ValueError(f"Sheet {sheet_name!r} not found in {spreadsheet_id}")


def load_ticket_config(tid: str) -> dict:
    """Đọc spreadsheet_id từ docs/tickets/{id}/sheet.json:

        {"spreadsheet_id": "..."}

    Mỗi ticket một file — không hardcode ID trong script.
    """
    cfg_path = ROOT / "docs" / "tickets" / tid / "sheet.json"
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        if cfg.get("spreadsheet_id"):
            return cfg
    raise SystemExit(
        f"Chua co spreadsheet_id cho ticket {tid}. "
        f"Tao docs/tickets/{tid}/sheet.json voi {{\"spreadsheet_id\": \"...\"}}"
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("ticket", nargs="+")
    parser.add_argument("--md-only", action="store_true")
    parser.add_argument("--export-json", type=Path, help="Write sheet rows JSON (no API)")
    parser.add_argument(
        "--update-col",
        metavar="YYYY/MM/DD",
        help="Mode B: chen cot 'Update <ngay>' moi, ghi 'Giu nguyen' / delta gach+xanh",
    )
    parser.add_argument(
        "--ack-ba-edit",
        action="store_true",
        help="BA xac nhan da sua tay: lay ban hien tai lam moc moi, khong hoi lai",
    )
    parser.add_argument(
        "--ack-sheet-edit",
        action="store_true",
        help=(
            "Xac nhan Sheet 1.REQ da bi sua truc tiep (khong qua .md) va DONG Y ghi de — "
            "guard chong mat noi dung ai do vua sua tay tren Sheet (su co #273969 2026-08-25)"
        ),
    )
    parser.add_argument(
        "--allow-req",
        action="append",
        default=None,
        metavar="ID",
        help=(
            "Mode B: khai bao REQ id duoc PHEP doi Description trong luot nay "
            "(lap lai --allow-req cho tung id). REQ nao Description doi so voi "
            "lan sync truoc ma KHONG nam trong danh sach nay se bi CHAN, khong "
            "ghi gi len Sheet — guard cho FC-07 (#273663): tranh find & replace "
            "hang loat sua nham REQ ngoai pham vi Q&A dang ap dung."
        ),
    )
    args = parser.parse_args()

    for tid in args.ticket:
        md_path = ROOT / "docs" / "tickets" / tid / "requirements.md"
        if not md_path.exists():
            print(f"{tid}: khong thay {md_path}")
            return 1
        rows = parse_rows(md_path)
        ref_rows = parse_ref_rows(md_path)
        state = load_state(tid)
        prev_snapshot = state.get("req_snapshot") or {}

        if args.export_json:
            export_rows_json(md_path, args.export_json)
            print(f"{tid}: exported JSON -> {args.export_json}")
        print(f"{tid}: {len(rows)} REQ, {len(ref_rows)} ref docs ready")

        # BA sua tay: chi canh bao o Mode B / auto-run (--update-col).
        # Mode A la lan BA chu dong yeu cau gen lai -> ban moi chinh la moc moi,
        # khong hoi lai chinh minh vua sua.
        warning = check_manual_edit(tid, md_path, state) if args.update_col else None
        if warning:
            if args.ack_ba_edit:
                state["ba_ack"] = {"hash": md_fingerprint(md_path), "at": args.update_col or ""}
                print(f"{tid}: da ghi nhan BA sua tay — lay ban hien tai lam moc moi")
            else:
                print(f"[!] {tid}: {warning}")
                print("    BA co y sua  -> chay lai voi --ack-ba-edit")
                print("    Skill ghi de -> xac nhan voi BA truoc khi chay lai")
                return 2

        # Guard pham vi Mode B (FC-07 #273663) — chi ap dung khi thuc su co
        # --update-col (Mode B/auto-run); Mode A khong gioi han pham vi.
        if args.update_col:
            allowed = set(args.allow_req or [])
            violations = detect_out_of_scope_changes(rows, prev_snapshot, allowed)
            if violations:
                ids = ", ".join(f"#{v}" for v in violations)
                print(f"[!] {tid}: REQ {ids} co Description doi nhung KHONG duoc khai bao --allow-req.")
                print("    Neu day la thay doi CO CHU DICH (thuoc pham vi Q&A dang ap dung):")
                print(
                    "      chay lai voi "
                    + " ".join(f"--allow-req {v}" for v in violations)
                    + " --update-col "
                    + args.update_col
                )
                print("    Neu KHONG chu dich (vd lo chay find & replace ca file):")
                print("      revert Description cac REQ do ve dung ban truoc, chi giu doi o REQ dang Mode B")
                return 4

        if args.md_only:
            save_state(tid, {**state, "requirements_md_hash": md_fingerprint(md_path)})
            continue

        cfg = load_ticket_config(tid)

        # Guard Sheet bi sua truc tiep (su co #273969 2026-08-25) — chay TRUOC moi
        # lan ghi, ca Mode A lan Mode B, vi Investigation Sheet dung chung nen ai
        # cung co the sua bat cu luc nao, khong rieng luc --update-col.
        from googleapiclient.discovery import build as _build_sheets_service

        _cred_path, _token_path = resolve_credential_paths()
        _creds = get_credentials(_cred_path, _token_path)
        _service = _build_sheets_service("sheets", "v4", credentials=_creds)
        sheet_warning = check_sheet_drift(_service, cfg["spreadsheet_id"], "1.REQ", rows, state)
        if sheet_warning:
            if args.ack_sheet_edit:
                current_sheet_hash = sheet_desc_fingerprint(
                    read_sheet_descriptions(_service, cfg["spreadsheet_id"], "1.REQ", len(rows))
                )
                state["sheet_ack"] = {"hash": current_sheet_hash}
                print(f"{tid}: da ghi nhan Sheet bi sua tay — dong y ghi de")
            else:
                print(f"[!] {tid}: {sheet_warning}")
                print("    Xem lai noi dung hien tai tren Sheet truoc khi quyet dinh:")
                print(f"      https://docs.google.com/spreadsheets/d/{cfg['spreadsheet_id']}/edit")
                print("    Dong y ghi de -> chay lai voi --ack-sheet-edit")
                print("    Muon giu ban tren Sheet -> copy noi dung do vao requirements.md truoc, khong chay sync")
                return 5

        header = None
        if args.update_col:
            # §3.2 investigation-req-sync.md: Mode B khong doi REQ nao -> khong
            # tao cot moi. Truoc day thieu check nay -> --update-col luon chen
            # cot du khi .md giong 100% snapshot truoc (BA review 2026-08-20,
            # phat hien khi test guard tren ticket #273663).
            if has_any_change(rows, prev_snapshot):
                header = next_update_header(state.get("update_columns", []), args.update_col)
            else:
                print(f"{tid}: khong REQ nao doi so voi lan sync truoc -> khong tao cot Update moi")

        sync_sheet(
            cfg["spreadsheet_id"],
            rows,
            ref_rows=ref_rows,
            new_update_column=header,
            prev_snapshot=prev_snapshot,
        )

        state["requirements_md_hash"] = md_fingerprint(md_path)
        state["req_snapshot"] = snapshot_of(rows, prev_snapshot)
        state["ba_ack"] = None
        if header:
            state["update_columns"] = [*state.get("update_columns", []), header]
        save_state(tid, state)

        msg = f"{tid}: synced Sheet 1.REQ (REQ + Reference)"
        if header:
            msg += f" + cot '{header}'"
        print(msg)

        # Doc lai Sheet that ngay sau khi ghi — tu xac nhan sync thanh cong, khong
        # chi tin la thanh cong vi khong co exception (loi that #272614 2026-08-12:
        # sua .md xong quen chay sync, khong ai bao Sheet dang cu).
        # Import cuc bo de tranh circular import (check_md_sheet_sync import nguoc lai file nay).
        from check_md_sheet_sync import check as verify_sync

        ok, mismatches = verify_sync(tid)
        if ok:
            print(f"{tid}: da doc lai Sheet — khop voi .md")
            # Fingerprint dung "rows" (nguon .md vua ghi) thay vi doc lai Sheet lan nua
            # — verify_sync() vua xac nhan 2 ben khop nen 2 cach tinh cho ket qua giong nhau.
            state["last_synced_sheet_hash"] = sheet_desc_fingerprint(
                [html_to_plain(r["desc_html"]) for r in rows]
            )
            state["sheet_ack"] = None
            save_state(tid, state)
        else:
            print(f"[!] {tid}: da ghi nhung Sheet VAN LECH sau khi doc lai:")
            for m in mismatches:
                print("    -", m)
            return 3
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
