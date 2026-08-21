#!/usr/bin/env python3
"""Bắt lỗi gõ dấu tiếng Việt (encoding-corruption) TỔNG QUÁT — không chỉ whitelist hẹp.

Bối cảnh: rule `encoding-corruption` trong `vocabulary.json` chỉ chặn đúng 3-4 cụm cụ thể
(`Chự`, `giờa`, `GiỞng`...) đã từng gặp thật ở ticket trước — mỗi khi có 1 lỗi gõ dấu MỚI (ví dụ
"quy đỏi" thay vì "quy đổi", "chua" thay vì "chưa") thì whitelist đó không bắt được, phải người
đọc bằng mắt mới thấy. Module này generalize: so khớp THEO KHUNG CHỮ (skeleton, bỏ dấu) với
`references/rules/vi_wordlist.json` — 1 wordlist các từ đúng đã dùng thật trong skill này.

Cách hoạt động: mỗi token trong text được bỏ dấu (deaccent) ra 1 "khung chữ" gốc (vd giữa/giờa/
giỏa đều có khung chữ "giua"). Nếu token KHÔNG có nguyên văn trong wordlist nhưng khung chữ của
nó khớp với 1 từ CÓ trong wordlist → nghi ngờ lỗi gõ dấu, báo ra kèm gợi ý từ đúng nhất trong
wordlist — không auto-fix (có thể là từ hiếm đúng nhưng chưa có trong wordlist), người dịch tự
xác nhận rồi sửa tay.

Dùng độc lập:
    python diacritics_check.py <file.txt>
Hoặc import làm module (validate_translation_snapshot.py đã wire sẵn):
    from diacritics_check import check_diacritics
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rules_loader  # noqa: E402

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

_DEACCENT_MAP = {
    "à": "a", "á": "a", "ả": "a", "ã": "a", "ạ": "a",
    "ă": "a", "ằ": "a", "ắ": "a", "ẳ": "a", "ẵ": "a", "ặ": "a",
    "â": "a", "ầ": "a", "ấ": "a", "ẩ": "a", "ẫ": "a", "ậ": "a",
    "đ": "d",
    "è": "e", "é": "e", "ẻ": "e", "ẽ": "e", "ẹ": "e",
    "ê": "e", "ề": "e", "ế": "e", "ể": "e", "ễ": "e", "ệ": "e",
    "ì": "i", "í": "i", "ỉ": "i", "ĩ": "i", "ị": "i",
    "ò": "o", "ó": "o", "ỏ": "o", "õ": "o", "ọ": "o",
    "ô": "o", "ồ": "o", "ố": "o", "ổ": "o", "ỗ": "o", "ộ": "o",
    "ơ": "o", "ờ": "o", "ớ": "o", "ở": "o", "ỡ": "o", "ợ": "o",
    "ù": "u", "ú": "u", "ủ": "u", "ũ": "u", "ụ": "u",
    "ư": "u", "ừ": "u", "ứ": "u", "ử": "u", "ữ": "u", "ự": "u",
    "ỳ": "y", "ý": "y", "ỷ": "y", "ỹ": "y", "ỵ": "y",
}

_WORD_RE = re.compile(
    r"[a-zA-Zàáảãạăằắẳẵặâầấẩẫậđèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵ"
    r"ÀÁẢÃẠĂẰẮẲẴẶÂẦẤẨẪẬĐÈÉẺẼẸÊỀẾỂỄỆÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴ]+"
)


# ư/ơ (và mọi thanh điệu của 2 nguyên âm này) rất dễ bị model gõ NHẦM SANG NHAU khi chọn sai
# Unicode codepoint (lỗi thật đã gặp: "giữa" -> "giờa"/"giởa" — ư bị gõ thành ơ, không phải chỉ sai
# thanh điệu trên CÙNG 1 nguyên âm). deaccent() thường (ư->u, ơ->o) không bắt được case này vì ra 2
# khung chữ khác nhau ("giua" vs "gioa"). Thêm 1 lớp "khung chữ gộp móc" (horn-merged): ư/ơ (mọi thanh
# điệu) đều quy về cùng 1 ký hiệu "H" — chỉ dùng làm lớp kiểm TỔ HỢP thứ 2, không thay cho khung chữ
# chính (tránh gộp nhầm quá rộng với mọi từ có nguyên âm o/u thường).
_HORN_CHARS = set("ưừứửữựơờớởỡợ")


def deaccent(word: str) -> str:
    return "".join(_DEACCENT_MAP.get(ch, ch) for ch in word.lower())


def deaccent_horn_merged(word: str) -> str:
    return "".join("H" if ch in _HORN_CHARS else _DEACCENT_MAP.get(ch, ch) for ch in word.lower())


def build_skeleton_map(words: list[str]) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for w in words:
        out.setdefault(deaccent(w), set()).add(w)
    return out


def build_horn_skeleton_map(words: list[str]) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for w in words:
        if any(ch in _HORN_CHARS for ch in w.lower()):
            out.setdefault(deaccent_horn_merged(w), set()).add(w)
    return out


def check_diacritics(text: str, wordlist: list[str] | None = None) -> list[str]:
    """Trả về list câu cảnh báo dạng '[dòng ~N] token lạ 'X' — có thể gõ nhầm dấu của 'Y'?'."""
    if wordlist is None:
        wordlist = rules_loader.load_vi_wordlist()
    known = set(w.lower() for w in wordlist)
    skeleton_map = build_skeleton_map(wordlist)
    horn_map = build_horn_skeleton_map(wordlist)

    findings = []
    for m in _WORD_RE.finditer(text):
        token = m.group()
        token_l = token.lower()
        if len(token_l) < 2 or token_l in known:
            continue
        candidates = set(skeleton_map.get(deaccent(token_l), ())) | set(
            horn_map.get(deaccent_horn_merged(token_l), ())
        )
        candidates.discard(token_l)
        if not candidates:
            continue
        # token không có nguyên văn trong wordlist nhưng khung chữ (thường hoặc gộp ư/ơ) khớp -> nghi lỗi gõ dấu
        line_no = text.count("\n", 0, m.start()) + 1
        gợi_ý = "/".join(sorted(candidates))
        findings.append(
            f"[dòng ~{line_no}] diacritics-check — gặp: {token!r}, khung chữ giống từ đã biết: "
            f"{gợi_ý!r}. Có thể lỗi gõ dấu (encoding-corruption) — kiểm tra lại, không auto-fix."
        )
    return findings


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 1:
        print("Usage: python diacritics_check.py <file>", file=sys.stderr)
        return 2
    path = Path(argv[0])
    if not path.is_file():
        print(f"[LỖI] Không thấy file: {path}", file=sys.stderr)
        return 2
    text = path.read_text(encoding="utf-8")
    findings = check_diacritics(text)
    if not findings:
        print("[PASS] Không phát hiện nghi vấn lỗi gõ dấu.")
        return 0
    print(f"[FAIL] {len(findings)} nghi vấn lỗi gõ dấu:", file=sys.stderr)
    for f in findings:
        print(f"  - {f}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
