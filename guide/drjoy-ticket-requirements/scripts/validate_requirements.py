#!/usr/bin/env python3
"""
Validate Dev requirements.md before handoff / sync Sheet 1.REQ.
Usage: python validate_requirements.py <path-to-requirements.md>
Exit 0 = pass (warnings OK), 1 = blocking errors.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

TERMS_JSON = Path(__file__).resolve().parent.parent / "references" / "forbidden-terms.json"

# Fallback khi thiếu forbidden-terms.json — nguồn sự thật là references/terminology.md
FALLBACK_RULES: list[tuple[str, str, str]] = [
    (r"\bphê duyệt\b", "Dùng «approve» — không «phê duyệt»", "error"),
    (r"\bnút\b", "Dùng «button» — không «nút»", "error"),
    (r"\bstaff\b", "Dùng «user» — không «staff»", "error"),
    (r"##\s*3\.", "Không thêm mục 3+ — chỉ §1 Requirements + §2 Reference Documents", "error"),
]


def load_term_rules() -> list[tuple[str, str, str, bool]]:
    """(pattern, message, severity, case_sensitive) — từ forbidden-terms.json.

    Mặc định so khớp bỏ qua hoa/thường. Rule về viết hoa phải đặt
    `"case_sensitive": true`, nếu không `re.I` sẽ khớp cả dạng viết đúng.
    """
    try:
        data = json.loads(TERMS_JSON.read_text(encoding="utf-8"))
        rules = [
            (r["pattern"], r["message"], r.get("severity", "error"), bool(r.get("case_sensitive")))
            for r in data.get("rules", [])
            if r.get("pattern") and r.get("message")
        ]
        if rules:
            return rules
    except (OSError, json.JSONDecodeError, KeyError, TypeError):
        pass
    return [(p, m, s, False) for p, m, s in FALLBACK_RULES]

REQ_SECTION = re.compile(r"^##\s*1\.\s*Requirements\s*$", re.M)
REF_SECTION = re.compile(r"^##\s*2\.\s*Reference Documents\s*$", re.M)
TABLE = re.compile(r"<table[\s\S]*?</table>", re.I)
PAYROLL_HUONG_A = re.compile(r"Payroll nhánh.*Hướng A", re.I)


def is_payroll_huong_a(content: str) -> bool:
    """Ticket tính lương mới (Hướng A) — REQ ngắn kiểu #265139, không Hiện tại/Update.

    Marker: HTML comment ``<!-- Payroll nhánh: Hướng A -->`` (hoặc cùng cụm trong file).
    Không còn phụ thuộc khối ``## BA-ONLY``.
    """
    return bool(PAYROLL_HUONG_A.search(content))


def extract_req_table(content: str) -> str | None:
    m1 = REQ_SECTION.search(content)
    if not m1:
        return None
    rest = content[m1.end() :]
    m2 = REF_SECTION.search(rest)
    block = rest[: m2.start()] if m2 else rest
    tm = TABLE.search(block)
    return tm.group(0) if tm else None


def _title_zone(desc_html: str) -> tuple[str, bool]:
    """Phần trước `<strong>Hiện tại:</strong>` — vùng tiêu đề MH (có thể nhiều
    dòng <strong> liên tiếp khi 1 REQ ảnh hưởng nhiều màn, chốt BA 2026-08-17).

    Trả về (zone, found) — found=False khi thiếu hẳn nhãn `Hiện tại:` (lỗi khác
    đã bắt riêng), tránh false-positive "nội dung ngoài <strong>" khi không xác
    định được ranh giới thật.
    """
    m = re.search(r"<strong>Hiện tại:</strong>", desc_html, re.I)
    if not m:
        return desc_html, False
    zone = re.sub(r"(<br>)+$", "", desc_html[: m.start()])
    return zone, True


def count_strong_outside_allowed(desc_html: str) -> list[str]:
    """Bold chỉ được: (các) dòng tiêu đề MH ở đầu, Hiện tại:, Update:."""
    title_zone, found = _title_zone(desc_html)
    allowed_spans: list[tuple[int, int]] = []
    for m in re.finditer(r"<strong>.*?</strong>", title_zone, re.S | re.I):
        allowed_spans.append(m.span())
    for pat in (r"<strong>Hiện tại:</strong>", r"<strong>Update:</strong>"):
        m = re.search(pat, desc_html, re.I)
        if m:
            allowed_spans.append(m.span())

    errs: list[str] = []
    if found:
        stripped = re.sub(r"<strong>.*?</strong>", "", title_zone, flags=re.S | re.I)
        stripped = stripped.replace("<br>", "").strip()
        if stripped:
            errs.append(f"Description: có nội dung ngoài <strong> ở vùng tiêu đề — «{stripped[:60]}»")

    for m in re.finditer(r"<strong>.*?</strong>", desc_html, re.S | re.I):
        s, e = m.span()
        if not any(a <= s and e <= b for a, b in allowed_spans):
            snippet = re.sub(r"\s+", " ", m.group(0))[:60]
            errs.append(f"Bold không hợp lệ trong Description: {snippet}…")
    return errs


# Nhieu ma man noi bang dau phay tren CUNG 1 dong <strong> tieu de — chot BA
# 2026-08-17: moi man phai tach 1 dong <strong> rieng, khong gop bang dau phay.
SCREEN_CODE = r"A[TP]\d{3,4}"
MULTI_SCREEN_COMMA = re.compile(rf"{SCREEN_CODE}[^<]*,\s*{SCREEN_CODE}", re.I)


def check_multi_screen_title(rid: str, desc_html: str) -> list[str]:
    out: list[str] = []
    title_zone, _found = _title_zone(desc_html)
    for m in re.finditer(r"<strong>(.*?)</strong>", title_zone, re.S | re.I):
        text = m.group(1)
        if MULTI_SCREEN_COMMA.search(text):
            out.append(
                f"REQ#{rid}: tiêu đề gộp nhiều mã màn bằng dấu phẩy trên 1 dòng — "
                f"mỗi màn phải tách 1 dòng <strong> riêng (writing-rules.md) — «{text[:60]}»"
            )
    return out


def check_bullet_punctuation(rid: str, desc_html: str) -> list[str]:
    """writing-rules.md §Văn phong: chỉ câu đủ chủ ngữ + vị ngữ mới có dấu chấm.

    Chỉ bắt 2 dạng chắc chắn là cụm, không đoán ngữ pháp:
      • sub-bullet (`&nbsp;&nbsp;•`) — gần như luôn là cụm danh từ
      • bullet mà phần sau dấu `:` cuối cùng là cụm ngắn (≤ 6 từ)

    "Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện" KHÔNG còn là ngoại lệ
    (đảo ngược chốt 2026-08-03 → chốt lại 2026-08-12) — cụm 8 từ nên heuristic
    short_tail (≤6) không tự bắt được; rule riêng nằm ở forbidden-terms.json.
    """
    out: list[str] = []
    for raw in desc_html.split("<br>"):
        line = re.sub(r"<[^>]+>", "", raw).replace("&nbsp;", " ").strip()
        if not line.startswith("•") or not line.endswith("."):
            continue
        is_sub = raw.strip().startswith("&nbsp;&nbsp;")
        tail = line.rsplit(":", 1)[-1].strip() if ":" in line else ""
        short_tail = bool(tail) and len(tail.split()) <= 6
        if is_sub or short_tail:
            out.append(
                f"REQ#{rid}: bullet là cụm, không nên có dấu chấm cuối — «{line[:70]}»"
            )
    return out


# Chữ cái đầu bullet phải viết hoa — BA review 2026-08-07. Chỉ bắt khi ký tự
# đầu là chữ Latin/VN thường; bullet mở đầu bằng JP / <code> / số thì bỏ qua.
# BA review 2026-08-18 (#273969): regex cu `[a-zà-ỹ]` la range Unicode tho —
# "Đ" (U+0110) nam GIUA "à" (U+00E0) va "ỹ" (~U+1EF9) theo thu tu code point,
# nen bi nham la chu thuong, bao sai voi MOI bullet bat dau bang "Đã"/"Được"/
# "Đề"... Fix: dung str.islower() — dua tren thuoc tinh case Unicode that,
# khong phu thuoc thu tu code point.
def check_bullet_capitalization(rid: str, desc_html: str) -> list[str]:
    out: list[str] = []
    for raw in desc_html.split("<br>"):
        line = re.sub(r"<[^>]+>", "", raw).replace("&nbsp;", " ").strip()
        if not line.startswith("•"):
            continue
        text = line.lstrip("•").strip()
        if text and text[0].isalpha() and text[0].islower():
            out.append(f"REQ#{rid}: bullet nên viết hoa chữ cái đầu — «{line[:70]}»")
    return out


def validate(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not path.exists():
        return [f"File không tồn tại: {path}"], warnings

    content = path.read_text(encoding="utf-8")

    if not REQ_SECTION.search(content):
        errors.append("Thiếu heading `## 1. Requirements`")
    if not REF_SECTION.search(content):
        errors.append("Thiếu heading `## 2. Reference Documents`")

    for pat, msg, severity, cs in load_term_rules():
        m = re.search(pat, content, 0 if cs else re.I)
        if m:
            hit = f"{msg} — thấy «{m.group(0)}»"
            (warnings if severity == "warning" else errors).append(hit)

    table = extract_req_table(content)
    if table is None and REQ_SECTION.search(content):
        errors.append("Không tìm thấy bảng HTML trong mục 1. Requirements")

    payroll_a = is_payroll_huong_a(content)

    if table:
        if "vertical-align:middle" not in table and "vertical-align: middle" not in table:
            warnings.append("Bảng REQ nên có `vertical-align:middle` trên `<td>`")

        rows = re.findall(r"<tr>\s*<td[^>]*>(\d+)</td>\s*<td[^>]*>([\s\S]*?)</td>", table, re.I)
        if not rows:
            errors.append("Bảng REQ không có hàng dữ liệu (ID + Description)")
        for rid, desc in rows:
            if not payroll_a:
                if "<strong>Hiện tại:</strong>" not in desc and "<strong>Hiện tại:</strong>" not in desc.lower():
                    errors.append(f"REQ#{rid}: thiếu thẻ `<strong>Hiện tại:</strong>`")
                if "<strong>Update:</strong>" not in desc and "<strong>update:</strong>" not in desc.lower():
                    errors.append(f"REQ#{rid}: thiếu thẻ `<strong>Update:</strong>`")
                errors.extend(count_strong_outside_allowed(desc))
                errors.extend(check_multi_screen_title(rid, desc))
                warnings.extend(check_bullet_punctuation(rid, desc))
                warnings.extend(check_bullet_capitalization(rid, desc))

    return errors, warnings


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python validate_requirements.py <requirements.md>", file=sys.stderr)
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
    sys.exit(main())
