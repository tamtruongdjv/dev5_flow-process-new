#!/usr/bin/env python3
"""Validate format thị giác (header CENTER, font Arial, row_count trim) qua dump JSON — thay
cho việc chỉ "tự kiểm bằng mắt" như trước đây.

Lý do cần script này: 3/3 ticket thật đã dịch đều bị BA chỉ ra lỗi format mà lẽ ra skill tự phát
hiện được nếu có công cụ kiểm tra thay vì chỉ dựa "tự kiểm bằng mắt" — dòng header để LEFT thay vì
CENTER, thiếu viền ở sheet không phải Điều kiện chung, trim nhầm cả sheet Summary. Viền bảng vẫn
KHÔNG kiểm được (get_cell_formats không trả về thông tin border — hạn chế của tool, không phải của
script này), nhưng CENTER/font/row_count hoàn toàn kiểm được vì các tool đã trả đúng field này.

Input: 1 file JSON duy nhất, gộp 2 phần dump agent đã gọi qua MCP trong lúc dịch:
{
  "cell_formats": [ <nguyên văn kết quả get_cell_formats cho mỗi sheet, gọi trên toàn bộ header
                      (ít nhất dòng 1-2) + vài dòng nội dung để kiểm font> , ... ],
  "sheet_list": <nguyên văn kết quả list_sheets (hoặc list_folder tương đương) của spreadsheet đích>
}
Không cần parse tay — agent chỉ cần dán/ghi lại đúng object mà MCP tool đã trả, gộp vào 1 file.

Cách dùng:
    python validate_format_snapshot.py <file.json>

Exit code: 0 nếu PASS; 1 nếu có ít nhất 1 lỗi format phát hiện được.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rules_loader  # noqa: E402

_CELL_RE = re.compile(r"^([A-Za-z]+)(\d+)$")

# Sheet quản lý nội bộ, KHÔNG trim row_count (xem SKILL.md mục "Sheet Summary").
NO_TRIM_SHEET_NAMES = {"Summary"}
TRIMMED_ROW_COUNT_MAX = 50   # sheet đã dịch (Điều kiện chung/Hạng mục/Bảng pattern) phải trim về sát nội dung
UNTRIMMED_ROW_COUNT_MIN = 100  # Summary phải giữ mặc định Google Sheet mới tạo (thường 1000)

# Sheet quản lý nội bộ, KHÔNG áp rule "2 dòng header phải CENTER" (xem format_rules.json mục
# header_rows_center_all_sheets — ngoại lệ thêm ở Ticket #4 vòng 2: Summary!A1:B2 là label:value
# thông thường, phải giữ LEFT, không phải header của bảng dữ liệu).
NO_CENTER_EXEMPT_SHEET_NAMES = {"Summary"}


def _row_of(cell_ref: str) -> int | None:
    m = _CELL_RE.match(cell_ref)
    return int(m.group(2)) if m else None


def check_header_center_and_font(cell_formats_dumps: list[dict]) -> list[str]:
    findings = []
    expected_font = rules_loader.load_format_rules().get("font_family", "Arial")
    for dump in cell_formats_dumps:
        for sheet in dump.get("sheets", []):
            sheet_name = sheet.get("sheetName", "?")
            for cell in sheet.get("cells", []):
                cell_ref = cell.get("cell", "")
                row = _row_of(cell_ref)
                if row in (1, 2) and sheet_name not in NO_CENTER_EXEMPT_SHEET_NAMES:
                    align = cell.get("horizontalAlignment")
                    if align and align != "CENTER":
                        findings.append(
                            f"[{sheet_name}!{cell_ref}] header dòng {row} horizontalAlignment="
                            f"{align!r}, kỳ vọng 'CENTER' (xem format_rules.json mục "
                            "header_rows_center_all_sheets)."
                        )
                font = cell.get("fontFamily")
                if font and font != expected_font:
                    findings.append(
                        f"[{sheet_name}!{cell_ref}] fontFamily={font!r}, kỳ vọng {expected_font!r}."
                    )
    return findings


def check_row_count_trim(sheet_list_dump: dict | None) -> list[str]:
    if not sheet_list_dump:
        return []
    findings = []
    for sheet in sheet_list_dump.get("sheets", []):
        props = sheet.get("properties", {})
        title = props.get("title", "?")
        row_count = props.get("gridProperties", {}).get("rowCount")
        if row_count is None:
            continue
        if title in NO_TRIM_SHEET_NAMES:
            if row_count < UNTRIMMED_ROW_COUNT_MIN:
                findings.append(
                    f"[sheet {title!r}] rowCount={row_count} — sheet này KHÔNG được trim "
                    f"(kỳ vọng giữ mặc định ≥{UNTRIMMED_ROW_COUNT_MIN}), xem SKILL.md mục 'Sheet Summary'."
                )
        else:
            if row_count > TRIMMED_ROW_COUNT_MAX:
                findings.append(
                    f"[sheet {title!r}] rowCount={row_count} — có vẻ CHƯA trim dòng thừa "
                    f"(kỳ vọng ≤{TRIMMED_ROW_COUNT_MAX} sau khi trim), xem checklist.md mục D.24."
                )
    return findings


def run_checks(data: dict) -> list[str]:
    findings = []
    findings += check_header_center_and_font(data.get("cell_formats", []))
    findings += check_row_count_trim(data.get("sheet_list"))
    return findings


def main(argv=None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 1:
        print("Usage: python validate_format_snapshot.py <file.json>", file=sys.stderr)
        return 2
    path = Path(argv[0])
    if not path.is_file():
        print(f"[LỖI] Không thấy file: {path}", file=sys.stderr)
        return 2
    data = json.loads(path.read_text(encoding="utf-8"))
    findings = run_checks(data)
    if not findings:
        print("[PASS] Không phát hiện lỗi header-center/font/row-count-trim.")
        print(
            "[GHI CHÚ] Script này KHÔNG kiểm được viền bảng (get_cell_formats không trả border) "
            "— vẫn phải tự kiểm bằng mắt theo checklist.md mục C.21."
        )
        return 0
    print(f"[FAIL] Phát hiện {len(findings)} lỗi format:", file=sys.stderr)
    for f in findings:
        print(f"  - {f}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
