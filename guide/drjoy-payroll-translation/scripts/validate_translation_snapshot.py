#!/usr/bin/env python3
"""Validate (và tự sửa được 1 phần) 1 snapshot text đã dịch (AT0060).

Không gọi Google Sheets API trực tiếp (skill dùng MCP để đọc/ghi, không phải script này).
Quy trình: sau khi dịch xong, agent lấy TOÀN BỘ nội dung đã ghi (mọi cell, mọi sheet — không tự
chọn 1 đoạn để dán, vì dễ bỏ sót đúng cell có lỗi) rồi chạy script này TRƯỚC KHI báo hoàn thành.

Mọi rule từ vựng lấy từ `references/rules/vocabulary.json` qua `rules_loader.py` — KHÔNG hardcode
rule trong file này. Sửa/thêm rule thì sửa đúng 1 chỗ ở JSON, validator và auto-fix đều nhận ngay,
không cần sửa code.

Chỉ bắt được lỗi ở dạng TEXT (từ vựng, mã hệ số OT, giá trị cột 単位 nếu snapshot có cấu trúc
JSON theo header, và lỗi gõ dấu tiếng Việt tổng quát qua `diacritics_check.py` — xem
`references/rules/vi_wordlist.json`). KHÔNG bắt được lỗi format thị giác (màu, viền, độ rộng cột,
horizontal align, dropdown có tồn tại hay không) — phần đó dùng `scripts/validate_format_snapshot.py`
(đọc dump `get_cell_formats`/`list_sheets`) hoặc tự kiểm bằng mắt theo `references/checklist.md` với
những gì cả 2 script đều không đọc được (viền — `get_cell_formats` không trả về thông tin border).

Cách dùng:
    python validate_translation_snapshot.py <file_snapshot.txt hoặc .json>       # chỉ chấm lỗi
    python validate_translation_snapshot.py --fix <file> [-o <file_output>]      # tự sửa rule
                                                                                    auto_fixable=true,
                                                                                    rồi chấm lại phần còn lại

Exit code: 0 nếu không phát hiện lỗi (sau khi fix, nếu có --fix); 1 nếu còn ít nhất 1 lỗi.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rules_loader  # noqa: E402
import diacritics_check  # noqa: E402

TEXT_RULES = [
    (note or rule_id, pattern, note or "(xem references/rules/vocabulary.json)")
    for rule_id, pattern, _good, _auto, note in rules_loader.compiled_vocab_rules()
]

ALLOWED_DON_VI = set(rules_loader.load_format_rules()["don_vi_options"])


def check_text(content: str) -> list[str]:
    findings = []
    for label, pattern, fix in TEXT_RULES:
        for m in pattern.finditer(content):
            line_no = content.count("\n", 0, m.start()) + 1
            findings.append(f"[dòng ~{line_no}] {label} — gặp: {m.group()!r}. Gợi ý: {fix}")
    return findings


def check_structured(data) -> list[str]:
    """Nếu snapshot là JSON list-of-rows có key '単位' (hoặc 'Đơn vị'), kiểm tra đúng 5 option chuẩn."""
    findings = []
    if not isinstance(data, list):
        return findings
    for i, row in enumerate(data):
        if not isinstance(row, dict):
            continue
        value = row.get("単位") or row.get("Đơn vị") or row.get("don_vi")
        if value is not None and value not in ALLOWED_DON_VI:
            findings.append(
                f"[row {i}] Cột 単位/Đơn vị = {value!r} không thuộc 5 option chuẩn "
                f"{sorted(ALLOWED_DON_VI)} — xem hangmuc-tinh-luong.md / rules/format_rules.json."
            )
    return findings


def run_checks(raw: str) -> list[str]:
    findings = check_text(raw)
    findings += diacritics_check.check_diacritics(raw)
    try:
        data = json.loads(raw)
        findings += check_structured(data)
    except json.JSONDecodeError:
        pass  # snapshot dạng text thuần — bỏ qua check structured
    return findings


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]

    do_fix = "--fix" in argv
    if do_fix:
        argv = [a for a in argv if a != "--fix"]

    out_path = None
    if "-o" in argv:
        idx = argv.index("-o")
        out_path = Path(argv[idx + 1])
        argv = argv[:idx] + argv[idx + 2 :]

    if len(argv) != 1:
        print(
            "Usage: python validate_translation_snapshot.py [--fix] <file> [-o <output>]",
            file=sys.stderr,
        )
        return 2
    path = Path(argv[0])
    if not path.is_file():
        print(f"[LỖI] Không thấy file: {path}", file=sys.stderr)
        return 2

    raw = path.read_text(encoding="utf-8")

    if do_fix:
        fixed, applied = rules_loader.apply_auto_fixes(raw)
        if applied:
            print(f"[FIX] Đã tự sửa {len(applied)} rule:")
            for line in applied:
                print(f"  - {line}")
        else:
            print("[FIX] Không có rule auto_fixable nào khớp — không có gì để tự sửa.")
        dest = out_path or path
        dest.write_text(fixed, encoding="utf-8")
        print(f"[FIX] Đã ghi kết quả vào: {dest}")
        raw = fixed

    findings = run_checks(raw)

    if not findings:
        print("[PASS] Không phát hiện lỗi từ vựng/mã đã biết.")
        return 0

    print(f"[FAIL] Phát hiện {len(findings)} lỗi:", file=sys.stderr)
    for f in findings:
        print(f"  - {f}", file=sys.stderr)
    if do_fix:
        print(
            "  (đây là các rule KHÔNG auto_fixable — có nhiều biến thể/cần đọc ngữ cảnh, phải sửa tay)",
            file=sys.stderr,
        )
    return 1


if __name__ == "__main__":
    sys.exit(main())
