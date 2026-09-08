#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Validate Study / Review-VP / Delta report có đủ mục bắt buộc.

Dùng trước khi Done / handoff giai đoạn 2 (self-check.md mục D).
Không phụ thuộc thư viện ngoài — chỉ stdlib.

Cách dùng:
    python validate_report.py <file.md> --mode study|review-vp|delta
    python validate_report.py <file.md> --mode study --depth quick
    type report.md | python validate_report.py - --mode delta

Exit: 0 = Pass, 1 = Fail (thiếu mục / vi phạm), 2 = lỗi đầu vào.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

# Mỗi rule: (label, list regex — khớp nếu BẤT KỲ pattern match, ignore case)
REQUIRED = {
    "study": [
        ("Phạm vi (In/Out/BA)", [r"phạm\s*vi", r"in\s*scope", r"out\s*of\s*scope", r"cần\s*ba"]),
        ("IPO", [r"\bipo\b", r"input\s*[|/].*process", r"input\s*[-–—].*process"]),
        ("Regression", [r"regression"]),
        ("Q&A", [r"q\s*&\s*a", r"câu\s*hỏi", r"blocking"]),
        ("Hướng test / đề xuất", [r"hướng\s*test", r"đề\s*xuất", r"test\s*area"]),
        ("Ước lượng thời gian", [r"ước\s*lượng\s*thời\s*gian", r"phút\s*\(tay\)", r"phút\s*\(skill\)"]),
    ],
    "review-vp": [
        ("Issue list", [r"issue\s*list", r"logic\s*sai", r"thiếu\s*coverage"]),
        ("Thiếu so với REQ", [r"thiếu\s*so\s*với"]),
        ("Thừa / ngoài phạm vi", [r"thừa", r"ngoài\s*phạm\s*vi"]),
        ("Q&A blocking", [r"q\s*&\s*a", r"blocking"]),
        ("Kết luận", [r"kết\s*luận", r"approve", r"cần\s*sửa\s*vp", r"confirm\s*ba"]),
        ("Ước lượng thời gian", [r"ước\s*lượng\s*thời\s*gian", r"phút\s*\(tay\)", r"phút\s*\(skill\)"]),
    ],
    "delta": [
        ("Tham chiếu bản trước", [r"tham\s*chiếu", r"bản\s*trước", r"báo\s*cáo\s*trước"]),
        ("Phần bị ảnh hưởng", [r"ảnh\s*hưởng", r"giữ\s*nguyên", r"phần\s*(bị\s*)?(đổi|update)"]),
        ("Regression", [r"regression"]),
        ("Q&A", [r"q\s*&\s*a"]),
        ("Kết luận mức ảnh hưởng", [r"nhỏ|vừa|lớn", r"kết\s*luận"]),
        ("Ước lượng thời gian", [r"ước\s*lượng\s*thời\s*gian", r"phút\s*\(tay\)", r"phút\s*\(skill\)"]),
    ],
}

# Vi phạm giai đoạn 2 — có trong báo cáo giai đoạn 1 → Fail
FORBIDDEN = [
    ("Bảng Viewpoint (Input|Output|Priority)", r"input\s*\|\s*output\s*\|\s*priority"),
    ("Test Case Steps/Expected chi tiết", r"(?i)(precondition|preconditions).{0,40}(steps?|expected)"),
]


def normalize(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n")


def has_any(text: str, patterns: list[str]) -> bool:
    return any(re.search(p, text, re.IGNORECASE | re.DOTALL) for p in patterns)


def validate(text: str, mode: str, depth: str) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    if not text.strip():
        return ["Báo cáo rỗng."], warnings

    for label, patterns in REQUIRED[mode]:
        if not has_any(text, patterns):
            errors.append(f"Thiếu mục bắt buộc: {label}")

    for label, pattern in FORBIDDEN:
        if re.search(pattern, text, re.IGNORECASE | re.DOTALL):
            errors.append(f"Vi phạm scope giai đoạn 1 (có dấu hiệu giai đoạn 2): {label}")

    # Soft: Q&A nên có Blocking Có/Không
    if has_any(text, [r"q\s*&\s*a", r"blocking"]) and not has_any(
        text, [r"\|\s*(có|không)\s*\|", r"blocking\s*[:：]?\s*(có|không)"]
    ):
        warnings.append("Q&A: nên ghi Blocking Có/Không rõ từng câu.")

    if depth == "quick" and mode == "study" and not has_any(text, [r"\bquick\b", r"rút\s*gọn", r"depth"]):
        warnings.append("depth=quick nhưng báo cáo chưa ghi nhận depth (nên ghi quick ở đầu báo cáo).")

    return errors, warnings


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Validate báo cáo phan-tich-tai-lieu")
    p.add_argument("report", help="Đường dẫn file .md hoặc '-' để đọc stdin")
    p.add_argument(
        "--mode",
        required=True,
        choices=("study", "review-vp", "delta"),
        help="Mode báo cáo",
    )
    p.add_argument(
        "--depth",
        choices=("full", "quick"),
        default="full",
        help="Report depth (mặc định full)",
    )
    args = p.parse_args(argv)

    try:
        if args.report == "-":
            text = sys.stdin.read()
            src = "stdin"
        else:
            path = Path(args.report)
            if not path.is_file():
                print(f"[LỖI] Không thấy file: {path}", file=sys.stderr)
                return 2
            text = path.read_text(encoding="utf-8")
            src = str(path)
    except OSError as e:
        print(f"[LỖI] Không đọc được báo cáo: {e}", file=sys.stderr)
        return 2
    except UnicodeDecodeError as e:
        print(f"[LỖI] File không phải UTF-8: {e}", file=sys.stderr)
        return 2

    text = normalize(text)
    errors, warnings = validate(text, args.mode, args.depth)

    print(f"Skill : phan-tich-tai-lieu")
    print(f"Source: {src}")
    print(f"Mode  : {args.mode}  depth={args.depth}")
    print("-" * 60)
    for w in warnings:
        print(f"  WARN  {w}")
    if errors:
        for e in errors:
            print(f"  FAIL  {e}")
        print("-" * 60)
        print(f"[FAIL] {len(errors)} lỗi — sửa báo cáo rồi chạy lại trước Done/handoff.")
        return 1

    print("  PASS  Đủ mục bắt buộc; không phát hiện vi phạm giai đoạn 2.")
    print("-" * 60)
    print("[PASS] Báo cáo đạt validate_report → có thể self-check / handoff.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
