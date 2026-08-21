#!/usr/bin/env python3
"""Load cấu hình JSON dùng chung (từ vựng/category/màu/format) cho AT0060.

Nguồn sự thật DUY NHẤT nằm ở `references/rules/*.json` — mọi script (validator, agent khi apply
format) đều PHẢI đọc qua module này, không hardcode lại giá trị trong code hay trong prompt.
Tìm thư mục `references/rules/` tương đối theo vị trí file này (`scripts/../references/rules`) nên
chạy đúng dù gọi từ đâu, không cần biết trước đường dẫn tuyệt đối của skill.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

RULES_DIR = Path(__file__).resolve().parent.parent / "references" / "rules"


def _load(name: str) -> Any:
    path = RULES_DIR / name
    if not path.is_file():
        raise FileNotFoundError(
            f"Không thấy {path}. rules_loader.py tìm theo vị trí tương đối scripts/../references/rules "
            "— kiểm tra lại cấu trúc thư mục skill có bị di chuyển/đổi tên không."
        )
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def load_vocabulary() -> list[dict]:
    """Toàn bộ entry từ vựng (tra cứu khi dịch + dò lỗi sau khi dịch), xem
    references/rules/vocabulary.json. Đây là file GỘP CHUNG (2026-08-20) — trước đây tách riêng
    vocab_fixes.json (dò lỗi) và workform_gloss.json (tra cứu Workform), nay gộp vì cả hai đều là
    "từ vựng cần kiểm", chỉ khác thời điểm dùng (field `jp`+`good` = tra cứu lúc dịch; field
    `bad_regex` = dò lỗi sau khi dịch — 1 entry có thể có cả 2)."""
    return _load("vocabulary.json")["entries"]


def entries_by_category(category: str) -> list[dict]:
    """Lọc entry theo category (xem vocabulary.json _meta.categories) — dùng khi cần rà toàn bộ
    1 nhóm từ vựng cùng lúc, ví dụ entries_by_category("workform") ra hết entry liên quan Workform
    (cả tra cứu lẫn dò lỗi) mà không phải đọc lẫn với từ vựng khác."""
    return [e for e in load_vocabulary() if e.get("category") == category]


def load_categories() -> list[dict]:
    """Bảng 31 category cố định (Điều kiện chung), xem references/rules/categories.json."""
    return _load("categories.json")["categories"]


def load_colors() -> dict:
    """Mã màu hex dùng khi format sheet, xem references/rules/colors.json."""
    return _load("colors.json")


def load_format_rules() -> dict:
    """Hằng số format (font/align/wrap/border/độ rộng cột), xem references/rules/format_rules.json."""
    return _load("format_rules.json")


def workform_gloss_lookup() -> dict[str, str]:
    """Map JP token Workform -> gloss cố định (jp -> good), lấy từ entry category='workform' có
    field `jp` trong vocabulary.json (entry dò-lỗi-thuần như 'old-workform-gloss-fulltime' không có
    `jp` nên tự động không lọt vào đây)."""
    return {e["jp"]: e["good"] for e in entries_by_category("workform") if e.get("jp")}


def load_vi_wordlist() -> list[str]:
    """Wordlist tiếng Việt đúng, dùng đối chiếu bắt lỗi gõ dấu — xem references/rules/vi_wordlist.json
    và scripts/diacritics_check.py."""
    return _load("vi_wordlist.json")["words"]


def compiled_vocab_rules() -> list[tuple[str, re.Pattern, str | None, bool, str]]:
    """Trả về (id, compiled_regex, good_hoặc_None, auto_fixable, note) cho mỗi entry trong
    vocabulary.json CÓ `bad_regex` (entry tra-cứu-thuần như 'workform-nashi' không có bad_regex nên
    không sinh ra rule dò lỗi ở đây — entry đó chỉ dùng để tra cứu lúc dịch qua workform_gloss_lookup()
    hoặc entries_by_category())."""
    rules = []
    for item in load_vocabulary():
        bad_regex = item.get("bad_regex")
        if not bad_regex:
            continue
        rules.append(
            (
                item["id"],
                re.compile(bad_regex),
                item.get("good"),
                bool(item.get("auto_fixable", False)),
                item.get("note", ""),
            )
        )
    return rules


def apply_auto_fixes(text: str) -> tuple[str, list[str]]:
    """Áp mọi rule auto_fixable=true (chỉ những rule có 'good' là chuỗi cố định, không dùng cho
    regex có nhóm bắt biến thể — những rule đó vẫn cần sửa tay, chỉ được cảnh báo)."""
    applied = []
    for rule_id, pattern, good, auto_fixable, note in compiled_vocab_rules():
        if not auto_fixable or good is None:
            continue
        new_text, n = pattern.subn(good, text)
        if n:
            applied.append(f"{rule_id}: đã tự sửa {n} chỗ ({note})")
            text = new_text
    return text, applied


def category_lookup() -> dict[str, str]:
    """Map tên category JP -> tên VN chuẩn, dùng khi match category theo JP name (không theo vị trí dòng)."""
    return {c["jp"]: c["vn"] for c in load_categories()}


if __name__ == "__main__":
    vocab = load_vocabulary()
    with_lookup = [e for e in vocab if e.get("jp")]
    with_detector = [e for e in vocab if e.get("bad_regex")]
    print(f"vocabulary: {len(vocab)} entry ({len(with_lookup)} có tra cứu jp, {len(with_detector)} có dò lỗi bad_regex)")
    print(f"categories: {len(load_categories())} category")
    print(f"colors keys: {list(load_colors().keys())}")
    print(f"format_rules keys: {list(load_format_rules().keys())}")
    print(f"workform entries: {len(entries_by_category('workform'))}")
    print(f"vi_wordlist: {len(load_vi_wordlist())} words")
