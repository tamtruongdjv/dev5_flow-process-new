#!/usr/bin/env python3
"""Validate cau hoi VN + JP truoc khi ghi len Sheet 2b/2.Q&A.

Q&A truoc gio KHONG co may kiem nao (khac REQ da co validate_requirements.py) —
day la nguyen nhan truc tiep loi "User Detail" lot vao text JP, va ca that quan
trong hon: cot 質問_VN chi ton tai tren Sheet, chua bao gio co ban goc trong
qa-proposed.md nen chua bao gio duoc validate — fact sai o Q3 (VN) va "nhãn"
(VN) lot qua ma khong ai biet (BA review 2026-08-13).

Usage: python validate_qa.py <qa-proposed.md>
Exit 0 = pass (warning OK), 1 = loi chan.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    try:
        stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

from validate_requirements import load_term_rules  # noqa: E402 — tai dung rule VN (nhan, so viet chu, viet hoa...)

# Tu/ma duoc phep xuat hien nguyen van trong cau hoi JP (san pham, dinh dang, ma man hinh).
# Bat ky chuoi Latin nao khac (vd. "User Detail", "format", "detail") deu bi flag —
# BA phai viet lai bang tieng Nhat thuan, khach JP khong quan tam text tieng Anh chen vao.
ALLOWLIST = {
    "excel", "pdf", "zip", "csv", "id", "url", "figma", "hyperlink", "top",
}
ALLOWLIST_PATTERNS = [
    re.compile(r"^AT\d{4}$", re.I),
    re.compile(r"^AP\d{4}$", re.I),
    re.compile(r"^Q\d{1,2}$"),  # tham chieu cheo so cau hoi trong cung bang (vd. "Q2で..."), khong phai tu vung can dich
]

LATIN_WORD = re.compile(r"[A-Za-z][A-Za-z0-9]*")
URL_RE = re.compile(r"https?://\S+")

# Cum keigo qua dai — nhac don gian hoa ve the masu thuong, khong dung kinh ngu chong chat
# (BA review 2026-08-07: "khong can kinh ngu qua nhieu, dung the masu la du").
HEAVY_KEIGO = [
    "させていただけますでしょうか",
    "ご教示いただけますと幸い",
    "ご確認させてください",
    "していただけますでしょうか",
]


def find_english_words(jp_text: str) -> list[str]:
    """Tra ve danh sach tu Latin khong nam trong allowlist (dung cho cot JP).

    URL (vd. link Google Sheets dinh kem lam mau) duoc bo qua truoc khi quet —
    dia chi ky thuat khong phai van JP can viet thuan, khac voi tu tieng Anh
    chen vao cau (BA review 2026-08-14, loi that: link Format sheet #272614 Q2/Q3
    bi bao loi vi cac doan duong dan bi doc nham la tu tieng Anh).
    """
    jp_text = URL_RE.sub("", jp_text)
    hits: list[str] = []
    for m in LATIN_WORD.finditer(jp_text):
        word = m.group()
        if word.lower() in ALLOWLIST:
            continue
        if any(p.match(word) for p in ALLOWLIST_PATTERNS):
            continue
        if len(word) < 2:
            continue
        hits.append(word)
    return hits


def check_sentence_per_line(text: str) -> int:
    """Dem so cham cau (。 hoac .) khong ngay sau la newline — ap dung ca VN va JP
    (BA review 2026-08-12/13: ket thuc mot cau/y thi xuong dong).
    Tra ve so luong vi pham (heuristic, khong chan cung — chi canh bao).
    """
    count = 0
    for m in re.finditer("[。]|(?<=[a-zà-ỹ0-9])\\. ", text):
        after = text[m.end() : m.end() + 1]
        if after not in ("", "\n"):
            count += 1
    return count


def check_heavy_keigo(jp_text: str) -> list[str]:
    return [p for p in HEAVY_KEIGO if p in jp_text]


# Nhieu ma man noi bang dau phay tren 1 dong o cot 画面ID — chot BA 2026-08-17:
# comma khien Sheet cat bot khong hien het ma, phai xuong dong rieng (<br>).
SCREEN_ID_COMMA = re.compile(r"A[TP]\d{3,4}\s*,\s*A[TP]\d{3,4}", re.I)


def check_screen_id_column(screen_id_raw: str) -> bool:
    """True neu cot 画面ID gop nhieu ma man bang dau phay tren cung 1 dong."""
    return bool(SCREEN_ID_COMMA.search(screen_id_raw or ""))


# Cac mau ket cau hoi JP hay bi lap co dinh — nhac da dang hoa (chot BA 2026-08-17).
OVERUSED_ENDINGS = ["でよろしいですか。", "でよいですか。", "てよいですか。", "てよろしいですか。"]


def find_overused_ending(jp_text: str) -> str | None:
    stripped = (jp_text or "").strip()
    for ending in OVERUSED_ENDINGS:
        if stripped.endswith(ending):
            return ending
    return None


def check_vn_text(vn_text: str) -> list[tuple[str, str]]:
    """Ap dung lai forbidden-terms.json (nhan, so viet chu, viet hoa giua cau...)
    cho cot 質問_VN — cot nay truoc gio KHONG duoc validate o dau ca.
    Tra ve [(message, severity)].
    """
    hits: list[tuple[str, str]] = []
    for pattern, message, severity, case_sensitive in load_term_rules():
        m = re.search(pattern, vn_text, 0 if case_sensitive else re.I)
        if m:
            hits.append((f"{message} — thấy «{m.group(0)}»", severity))
    return hits


def extract_qa_rows(md_path: Path) -> list[dict]:
    """Doc bang '## Câu hỏi' (VN + JP) trong qa-proposed.md.

    Ho tro 2 dinh dang cot cuoi bang:
      | # | 画面ID | 優先度 | 質問_VN | 質問_JP |   (moi — chuan tu 2026-08-13)
      | # | 画面ID | 優先度 | 質問_JP |             (cu — chi JP, tuong thich nguoc)
    """
    text = md_path.read_text(encoding="utf-8")
    marker = "## Câu hỏi"
    if marker not in text:
        return []
    idx = text.index(marker)
    section = text[idx:]
    end = section.find("\n## ", 1)
    if end != -1:
        section = section[:end]

    lines = [ln for ln in section.splitlines() if ln.strip().startswith("|")]
    header_cols: list[str] = []
    rows: list[dict] = []
    for line in lines:
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if not header_cols and any("質問" in c or c == "#" for c in cols):
            header_cols = cols
            continue
        if cols and cols[0].startswith("-"):
            continue
        if not cols or not cols[0].isdigit():
            continue
        row = dict(zip(header_cols, cols))
        row["_qnum"] = cols[0]
        rows.append(row)
    return rows


def _to_lines(cell: str) -> str:
    return re.sub(r"<br\s*/?>", "\n", cell or "")


def validate(md_path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not md_path.exists():
        return [f"File không tồn tại: {md_path}"], warnings

    rows = extract_qa_rows(md_path)
    if not rows:
        warnings.append("Không tìm thấy bảng '## Câu hỏi VN/JP' — bỏ qua kiểm tra nội dung")
        return errors, warnings

    endings: dict[str, list[str]] = {}
    for row in rows:
        qnum = row["_qnum"]

        screen_id = row.get("画面ID", "")
        if check_screen_id_column(screen_id):
            errors.append(
                f"Q{qnum}: cột 画面ID nối nhiều mã màn bằng dấu phẩy trên 1 dòng — "
                f"mỗi mã phải xuống dòng riêng (<br>), không dùng dấu phẩy — «{screen_id}»"
            )

        jp = _to_lines(row.get("質問_JP", ""))
        if jp:
            eng = find_english_words(jp)
            if eng:
                errors.append(f"Q{qnum} (JP): có từ tiếng Anh chen vào câu JP — {eng} (viết lại thuần tiếng Nhật)")
            bad_breaks = check_sentence_per_line(jp)
            if bad_breaks:
                warnings.append(f"Q{qnum} (JP): {bad_breaks} câu không xuống dòng — soát lại cách ngắt dòng")
            keigo = check_heavy_keigo(jp)
            if keigo:
                warnings.append(f"Q{qnum} (JP): kính ngữ dài {keigo} — cân nhắc rút gọn về thể masu thường")
            ending = find_overused_ending(jp)
            if ending:
                endings.setdefault(ending, []).append(qnum)

        vn = _to_lines(row.get("質問_VN", ""))
        if vn:
            for message, severity in check_vn_text(vn):
                (warnings if severity == "warning" else errors).append(f"Q{qnum} (VN): {message}")
            bad_breaks_vn = check_sentence_per_line(vn)
            if bad_breaks_vn:
                warnings.append(f"Q{qnum} (VN): {bad_breaks_vn} câu không xuống dòng — soát lại cách ngắt dòng")

    for ending, qnums in endings.items():
        if len(qnums) >= 2:
            labels = ", ".join(f"Q{q}" for q in qnums)
            warnings.append(
                f"{labels}: lặp cùng 1 cách kết câu hỏi «{ending}» — "
                f"nên đa dạng hoá cách hỏi (xem writing-rules.md mẫu câu hỏi JP)"
            )

    return errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_qa.py <qa-proposed.md>", file=sys.stderr)
        return 2
    path = Path(sys.argv[1])
    errors, warnings = validate(path)
    for w in warnings:
        print("WARN:", w)
    for e in errors:
        print("ERROR:", e)
    if errors:
        print(f"\nFAIL: {len(errors)} error(s)")
        return 1
    print(f"PASS ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
