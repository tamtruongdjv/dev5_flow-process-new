#!/usr/bin/env python3
"""Test validate_qa.py — bat tu tieng Anh chen JP, "nhan"/so viet chu/viet hoa o VN,
nhac ngat dong, nhac kinh ngu. Ca 2 cot VN va JP deu phai duoc kiem, khong chi JP."""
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

from validate_qa import (  # noqa: E402
    check_heavy_keigo,
    check_screen_id_column,
    check_sentence_per_line,
    check_vn_text,
    extract_qa_rows,
    find_english_words,
    find_overused_ending,
    validate,
)

fails: list[str] = []


def check(cond: bool, label: str) -> None:
    print(f"{'OK  ' if cond else 'FAIL'}: {label}")
    if not cond:
        fails.append(label)


# ---------------------------------------------------------------- find_english_words (JP)
check(
    find_english_words("ユーザー情報（User Detail）のヘッダー") == ["User", "Detail"],
    "bat dung 'User Detail' — loi that da xay ra",
)
check(find_english_words("休暇簿（Excel）のファイル") == [], "Excel nam trong allowlist -> khong bat")
check(find_english_words("AT0073の帳票作成") == [], "ma man hinh AT0073 -> khong bat")
check(find_english_words("Q2で案Aを選び") == [], "tham chieu so cau hoi Q2 -> khong bat, loi that #272614")
check(find_english_words("AT0000 TOPページ") == [], "'TOP' trong ten man hinh -> khong bat, loi that #269855")

# BA review 2026-08-14: link mau dinh kem (Google Sheets) bi doc nham thanh tu tieng Anh
# (loi that #272614 Q2/Q3 — "Investigation", "Format", cac doan duong dan trong URL).
check(
    find_english_words(
        "参考リンクはこちらです：https://docs.google.com/spreadsheets/d/1ihvjh2TF_P8NstbIJkA8h6RRES4uHZQpauu9_AfkzQs/edit?gid=176857419#gid=176857419"
    )
    == [],
    "URL dinh kem trong cau JP -> khong bi doc nham la tu tieng Anh, loi that #272614",
)

# ---------------------------------------------------------------- check_vn_text (loi that da xay ra o cot VN)
hits1 = check_vn_text("Ticket ghi nhãn option là 1ファイルにまとめる")
check(any("text label" in m for m, sev in hits1), "cot VN: bat dung 'nhãn' — loi that da xay ra, chua tung duoc kiem truoc gio")

hits2 = check_vn_text("gộp một User một sheet")
check(any("thường" in m or "User" in m for m, sev in hits2), "cot VN: bat 'User' viet hoa giua cau")

hits3 = check_vn_text("Áp dụng cho cả Hai loại")
check(any("chữ số" in m for m, sev in hits3), "cot VN: bat so viet bang chu (tai dung rule REQ)")

check(check_vn_text("Đề xuất áp dụng cho cả 3 loại, có đúng không?") == [], "cot VN thuan, dung quy uoc -> khong loi")

# ---------------------------------------------------------------- check_sentence_per_line (ap dung ca VN)
check(check_sentence_per_line("Câu một.\nCâu hai.") == 0, "VN: moi cau da xuong dong -> 0 vi pham")
check(check_sentence_per_line("Câu một. Câu hai.") == 1, "VN: 2 cau dinh lien -> 1 vi pham")
check(check_sentence_per_line("休暇簿でよいですか。\n次の文です。") == 0, "JP: moi cau da xuong dong -> 0 vi pham")
check(check_sentence_per_line("休暇簿でよいですか。次の文です。") == 1, "JP: 2 cau dinh lien -> 1 vi pham")

# ---------------------------------------------------------------- check_heavy_keigo
check(check_heavy_keigo("ご確認させてください。よろしいですか。") == ["ご確認させてください"], "bat dung cum kinh ngu dai")

# ---------------------------------------------------------------- check_screen_id_column (BA review 2026-08-17, #269855)
check(check_screen_id_column("AT0001, AP9014") is True, "cot 画面ID noi dau phay -> bat loi")
check(check_screen_id_column("AT0001<br>AP9014") is False, "cot 画面ID xuong dong <br> -> khong bat loi")
check(check_screen_id_column("AT0001") is False, "cot 画面ID 1 ma -> khong bat loi")

# ---------------------------------------------------------------- find_overused_ending (BA review 2026-08-17)
check(find_overused_ending("このデザインでよろしいですか。") == "でよろしいですか。", "bat dung mau ket 'でよろしいですか。'")
check(find_overused_ending("という認識で合っていますか。") is None, "mau ket da dang -> khong bat")

# ---------------------------------------------------------------- extract_qa_rows + validate — dinh dang MOI (VN+JP)
QA_MD_NEW = """# Q&A proposed

## Câu hỏi VN + JP（mirror tab `2.Q&A`）

| # | 画面ID | 優先度 | 質問_VN | 質問_JP |
| - | ------ | ------ | ------- | ------- |
| 1 | AT0073 | High | Đề xuất áp dụng cho cả 3 loại, có đúng không? | 休暇簿でよいですか。 |
| 2 | AT0073 | High | Ticket ghi nhãn option là 1ファイル.<br>Gộp một User một sheet có đúng không? | ユーザー情報（User Detail）のヘッダーです。よいですか。 |

## Trace nguồn nội bộ

khong lien quan
"""

with tempfile.TemporaryDirectory() as td:
    p = Path(td) / "qa-proposed.md"
    p.write_text(QA_MD_NEW, encoding="utf-8")

    rows = extract_qa_rows(p)
    check(len(rows) == 2, "extract dung 2 hang tu bang dinh dang moi (VN+JP)")
    check(rows[0]["質問_VN"] == "Đề xuất áp dụng cho cả 3 loại, có đúng không?", "hang 1 parse dung cot VN")
    check(rows[0]["質問_JP"] == "休暇簿でよいですか。", "hang 1 parse dung cot JP")

    errors, warnings = validate(p)
    check(any("Q2 (JP)" in e and "User" in e for e in errors), "validate() bat loi Q2 JP co tu tieng Anh")
    check(any("Q2 (VN)" in e and "nhãn" in e for e in errors), "validate() bat loi Q2 VN dung 'nhãn'")
    check(any("Q2 (VN)" in e and "User" in e for e in errors), "validate() bat loi Q2 VN viet hoa User giua cau")
    check(not any("Q1" in e for e in errors), "Q1 khong co loi (VN+JP deu dung quy uoc)")

    # dinh dang CU (chi JP) van phai doc duoc — tuong thich nguoc
    QA_MD_OLD = """# Q&A proposed

## Câu hỏi JP（mirror tab `2b`）

| # | 画面ID | 優先度 | 質問_JP |
| - | ------ | ------ | ------- |
| 1 | AT0073 | High | 休暇簿でよいですか。 |
"""
    p_old = Path(td) / "qa-old.md"
    p_old.write_text(QA_MD_OLD, encoding="utf-8")
    rows_old = extract_qa_rows(p_old)
    check(len(rows_old) == 1 and rows_old[0]["質問_JP"] == "休暇簿でよいですか。", "dinh dang cu (chi JP) van parse duoc")

    p2 = Path(td) / "no-marker.md"
    p2.write_text("# khong co bang Q&A", encoding="utf-8")
    errors2, warnings2 = validate(p2)
    check(not errors2 and warnings2, "thieu bang Cau hoi -> chi warning, khong loi cung")

    # ---------------------------------------------------------------- BA review 2026-08-17 (#269855):
    # cot 画面ID gop dau phay -> ERROR; lap cung 1 mau ket cau hoi -> WARNING
    QA_MD_STYLE = """# Q&A proposed

## Câu hỏi VN + JP（mirror tab `2.Q&A`）

| # | 画面ID | 優先度 | 質問_VN | 質問_JP |
| - | ------ | ------ | ------- | ------- |
| 1 | AT0001, AP9014 | High | Design da ok chua? | このデザインでよろしいですか。 |
| 2 | AT0001 | Normal | Bo tooltip co dung khong? | このツールチップの削除でよろしいですか。 |
"""
    p3 = Path(td) / "qa-style.md"
    p3.write_text(QA_MD_STYLE, encoding="utf-8")
    errors3, warnings3 = validate(p3)
    check(
        any("画面ID" in e and "Q1" in e for e in errors3),
        "validate() bat loi cot 画面ID Q1 noi dau phay",
    )
    check(
        any("lặp cùng 1 cách kết" in w and "Q1" in w and "Q2" in w for w in warnings3),
        "validate() canh bao lap cung 1 mau ket cau hoi giua Q1/Q2",
    )

print()
if fails:
    print(f"{len(fails)} FAIL:")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("Tat ca PASS")
