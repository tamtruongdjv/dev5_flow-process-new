#!/usr/bin/env python3
"""
Validate Attendance BA spec (docs/specs/at00xx.md) before handoff.
Usage: python scripts/validate_spec.py <path-to-spec.md>
Exit 0 = pass (warnings OK), 1 = blocking errors.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

# Each logical column: any alias in the set counts as present.
# Canonical on AT0024/AT0026 samples: Item | Item name | Mandatory
THEAD_COLUMN_ALIASES: list[tuple[str, set[str]]] = [
    ("#", {"#"}),
    ("Item", {"Item", "Tên trên màn hình", "Item (tên JP)"}),
    ("Item name", {"Item name", "Ý nghĩa", "Item name (tên VN)"}),
    ("Type", {"Type"}),
    ("Mandatory", {"Mandatory", "Bắt buộc"}),
    ("Default", {"Default"}),
    ("Description", {"Description"}),
]

ITEM_TABLE_MARKERS = ("Item", "Tên trên màn hình", "Item name", "Mandatory", "Bắt buộc")

# Forbidden-term lists (blocking / regression / forbidden_tech) tùy biến qua
# references/forbidden-terms.json — sửa file JSON đó, KHÔNG sửa code Python.
# Thiếu file / JSON lỗi → fallback rỗng (chỉ mất phần check thuật ngữ, các
# check cấu trúc HTML khác vẫn chạy đủ) kèm cảnh báo ra stderr.
FORBIDDEN_TERMS_PATH = Path(__file__).resolve().parent.parent / "references" / "forbidden-terms.json"


def _load_forbidden_terms(path: Path) -> tuple[
    list[tuple[str, str]], list[tuple[str, str]], list[tuple[str, str]]
]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        blocking = [(p, m) for p, m in data.get("blocking", [])]
        regression = [(p, m) for p, m in data.get("regression", [])]
        forbidden_tech = [(p, m) for p, m in data.get("forbidden_tech", [])]
        return blocking, regression, forbidden_tech
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(
            f"WARNING: khong doc duoc {path} ({exc}) — bo qua check thuat ngu tuy bien.",
            file=sys.stderr,
        )
        return [], [], []


BLOCKING_PHRASES, REGRESSION_PATTERNS, FORBIDDEN_TECH = _load_forbidden_terms(FORBIDDEN_TERMS_PATH)

NGAY_NGHI_BU = re.compile(r"ngày nghỉ bù")
DAIKYU = re.compile(r"代休")


def check_ngay_nghi_bu(content: str) -> list[str]:
    out: list[str] = []
    for i, line in enumerate(content.splitlines(), 1):
        if NGAY_NGHI_BU.search(line) and not DAIKYU.search(line):
            out.append(
                f"  L{i}: [«ngày nghỉ bù» ngoài ngữ cảnh 代休] {line.strip()[:120]}"
            )
    return out


def check_phrases(content: str, patterns: list[tuple[str, str]]) -> list[str]:
    out: list[str] = []
    for i, line in enumerate(content.splitlines(), 1):
        for pattern, label in patterns:
            if re.search(pattern, line):
                out.append(f"  L{i}: [{label}] {line.strip()[:120]}")
    return out


def check_pipe_table_item_section(content: str) -> list[str]:
    errors: list[str] = []
    for m in re.finditer(r"#{2,4}\s*1\.2\.3[^\n]*\n(?:.*\n){0,40}", content):
        block = m.group(0)
        if re.search(r"^\|.+\|\s*$", block, re.MULTILINE) and "---" in block:
            if "<table" not in block.lower():
                line_no = content[: m.start()].count("\n") + 1
                errors.append(
                    f"  L~{line_no}: gần 1.2.3 có Markdown pipe-table — "
                    "bắt buộc HTML <table> (colspan/br)"
                )
    return errors


def check_pipe_table_msg_section(content: str) -> list[str]:
    errors: list[str] = []
    for m in re.finditer(r"#{2,4}\s*1\.2\.4[^\n]*\n(.*?)(?=\n---|\n##\s)", content, re.DOTALL):
        block = m.group(1)
        if re.search(r"^\|.+\|\s*$", block, re.MULTILINE) and "---" in block:
            if "<table" not in block.lower():
                line_no = content[: m.start()].count("\n") + 1
                errors.append(
                    f"  L~{line_no}: mục 1.2.4 dùng Markdown pipe-table — "
                    "bắt buộc HTML <table> 5 cột (I3af4)"
                )
    return errors


def check_prose_121_section(content: str) -> list[str]:
    errors: list[str] = []
    for m in re.finditer(
        r"#{2,4}\s*1\.2\.1[^\n]*\n(.*?)(?=\n---|\n#{2,4}\s*1\.2\.2)",
        content,
        re.DOTALL,
    ):
        block = m.group(1)
        line_no = content[: m.start()].count("\n") + 1
        if re.search(r"^\s*•\s", block, re.MULTILINE):
            errors.append(
                f"  L~{line_no}: mục 1.2.1 dùng bullet prose — "
                "bắt buộc HTML <table> (# / Hạng mục / Mô tả)"
            )
        elif "<table" not in block.lower():
            errors.append(
                f"  L~{line_no}: mục 1.2.1 thiếu HTML <table> — cấm prose ngoài bảng"
            )
    return errors


def check_section2_pipe_table(content: str) -> list[str]:
    errors: list[str] = []
    for m in re.finditer(r"## 2\.[^\n]*\n(.*?)(?=\n##|\Z)", content, re.DOTALL):
        block = m.group(1)
        if re.search(r"^\|.+\|\s*$", block, re.MULTILINE) and "---" in block:
            if "<table" not in block.lower():
                line_no = content[: m.start()].count("\n") + 1
                errors.append(
                    f"  L~{line_no}: mục §2 dùng Markdown pipe-table — "
                    "bắt buộc HTML <table>"
                )
    return errors


def check_mockup_placeholder(content: str) -> list[str]:
    errors: list[str] = []
    for m in re.finditer(r"#{2,4}\s*1\.2\.2[^\n]*\n(.*?)(?=\n---|\n#{2,4}\s*1\.2\.3)", content, re.DOTALL):
        block = m.group(1)
        if re.search(r"^\|\s*\|\s*\|\s*$", block, re.MULTILINE):
            line_no = content[: m.start()].count("\n") + 1
            errors.append(
                f"  L~{line_no}: 1.2.2 có hàng mockup trống `| | |` (I7a) — "
                "gắn ảnh từ Figma/ảnh đính kèm hoặc ghi chú chờ ảnh có lý do"
            )
        if "bổ sung sau" in block.lower() or "placeholder" in block.lower():
            line_no = content[: m.start()].count("\n") + 1
            errors.append(
                f"  L~{line_no}: 1.2.2 còn placeholder mockup — "
                "bắt buộc lấy ảnh Figma/ảnh đính kèm khi nguồn có sẵn"
            )
    return errors


def check_table_preview_attrs(content: str) -> list[str]:
    warnings: list[str] = []
    for label, pattern in (
        ("1.2.3", r"#{2,4}\s*1\.2\.3[^\n]*\n\n(<table\b[^>]*>)"),
        ("1.2.1", r"#{2,4}\s*1\.2\.1[^\n]*\n\n(<table\b[^>]*>)"),
        ("1.2.4", r"#{2,4}\s*1\.2\.4[^\n]*\n\n(<table\b[^>]*>)"),
        ("§2", r"## 2\.[^\n]*\n\n(<table\b[^>]*>)"),
    ):
        m = re.search(pattern, content)
        if not m:
            continue
        tag = m.group(1)
        if 'border="1"' not in tag:
            line_no = content[: m.start()].count("\n") + 1
            warnings.append(
                f"  L~{line_no}: bảng {label} thiếu border=\"1\" — "
                "Preview Markdown có thể hiện như văn bản (I3ag4)"
            )
        block = content[m.start() : m.start() + 800]
        if "<colgroup" not in block:
            line_no = content[: m.start()].count("\n") + 1
            warnings.append(
                f"  L~{line_no}: bảng {label} thiếu <colgroup> — thêm tỷ lệ cột (I3ag4)"
            )
    return warnings


def check_html_table_blank_lines(content: str) -> list[str]:
    errors: list[str] = []
    for m in re.finditer(r"<table\b[^>]*>.*?</table>", content, re.DOTALL | re.IGNORECASE):
        block = m.group(0)
        for i, line in enumerate(block.splitlines()):
            if line.strip() == "":
                line_no = content[: m.start()].count("\n") + i + 1
                errors.append(
                    f"  L~{line_no}: dòng trống trong <table> — "
                    "Markdown Preview cắt bảng, phần sau hiện như văn bản (I3ag6)"
                )
                break
    return errors


def _th_labels(thead_html: str) -> list[str]:
    ths = re.findall(r"<th\b[^>]*>(.*?)</th>", thead_html, re.DOTALL | re.IGNORECASE)
    return [re.sub(r"<[^>]+>", "", th).strip() for th in ths]


def _is_item_detail_thead(labels: list[str]) -> bool:
    joined = " | ".join(labels)
    return any(m in joined for m in ITEM_TABLE_MARKERS) and "Description" in labels


def check_thead_html(content: str) -> list[str]:
    warnings: list[str] = []
    if "<table" not in content.lower():
        warnings.append("  Không thấy <table> HTML — 1.2.3 phải dùng HTML table")
        return warnings

    found_item_table = False
    for match in re.finditer(r"<thead\b[^>]*>(.*?)</thead>", content, re.DOTALL | re.IGNORECASE):
        labels = _th_labels(match.group(1))
        if not _is_item_detail_thead(labels):
            continue
        found_item_table = True
        label_set = set(labels)
        for canonical, aliases in THEAD_COLUMN_ALIASES:
            if label_set.isdisjoint(aliases):
                warnings.append(
                    f"  <thead> 1.2.3 thiếu cột «{canonical}» "
                    f"(chấp nhận alias: {', '.join(sorted(aliases))})"
                )
    if not found_item_table and "1.2.3" in content:
        warnings.append(
            "  Có mục 1.2.3 nhưng chưa thấy <thead> 7 cột Item/Item name "
            "(hoặc alias VN Tên trên màn hình / Ý nghĩa / Bắt buộc)"
        )
    return warnings


def check_default_no_list_markup(content: str) -> list[str]:
    errors: list[str] = []
    for table_match in re.finditer(
        r"<table\b[^>]*>.*?</table>", content, re.DOTALL | re.IGNORECASE
    ):
        table = table_match.group(0)
        thead_m = re.search(r"<thead\b[^>]*>(.*?)</thead>", table, re.DOTALL | re.IGNORECASE)
        if not thead_m:
            continue
        labels = _th_labels(thead_m.group(1))
        if "Default" not in labels:
            continue
        default_idx = labels.index("Default")
        tbody_m = re.search(r"<tbody\b[^>]*>(.*?)</tbody>", table, re.DOTALL | re.IGNORECASE)
        body = tbody_m.group(1) if tbody_m else table[thead_m.end() :]
        for tr in re.finditer(r"<tr\b[^>]*>(.*?)</tr>", body, re.DOTALL | re.IGNORECASE):
            if re.search(r"\bcolspan\s*=", tr.group(1), re.IGNORECASE):
                continue
            tds = re.findall(r"<td\b[^>]*>(.*?)</td>", tr.group(1), re.DOTALL | re.IGNORECASE)
            if len(tds) <= default_idx:
                continue
            cell = tds[default_idx]
            if re.search(r"<\s*(ul|ol|li)\b", cell, re.IGNORECASE):
                errors.append("  Cột Default có <ul>/<ol>/<li> — dùng text thẳng hoặc `-`")
    return errors


def check_msg_section_threshold(content: str) -> list[str]:
    """Warn when 1.2.4 Message exists but has ≤10 MSG rows — should fold into 1.2.3."""
    warnings: list[str] = []
    for m in re.finditer(
        r"#{2,4}\s*1\.2\.4[^\n]*(?:Message|MSG|Popup)[^\n]*\n(.*?)(?=\n---|\n##\s|\n####\s|\Z)",
        content,
        re.DOTALL | re.IGNORECASE,
    ):
        block = m.group(1)
        data_rows = len(re.findall(r"<tr>\s*<td>", block, re.IGNORECASE))
        if 0 < data_rows <= 10:
            line_no = content[: m.start()].count("\n") + 1
            warnings.append(
                f"  L~{line_no}: 1.2.4 Message/Popup có ~{data_rows} MSG (≤10) — "
                "gộp JP+(VN) vào item 1.2.3 và bỏ mục 1.2.4 (A2 / I3af2)"
            )
    return warnings


def validate(path: Path) -> tuple[list[str], list[str]]:
    content = path.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    errors.extend(check_phrases(content, BLOCKING_PHRASES))
    errors.extend(check_phrases(content, REGRESSION_PATTERNS))
    errors.extend(check_ngay_nghi_bu(content))
    errors.extend(check_pipe_table_item_section(content))
    errors.extend(check_pipe_table_msg_section(content))
    errors.extend(check_prose_121_section(content))
    errors.extend(check_section2_pipe_table(content))
    errors.extend(check_mockup_placeholder(content))
    errors.extend(check_default_no_list_markup(content))
    errors.extend(check_html_table_blank_lines(content))

    tech = check_phrases(content, FORBIDDEN_TECH)
    if tech:
        warnings.extend(["  [tech jargon — ưu tiên diễn đạt nghiệp vụ]"] + tech[:20])

    warnings.extend(check_thead_html(content))
    warnings.extend(check_table_preview_attrs(content))
    warnings.extend(check_msg_section_threshold(content))
    if "1.2.1" not in content or "1.2.2" not in content or "1.2.3" not in content:
        warnings.append("  Thiếu một trong các mục 1.2.1 / 1.2.2 / 1.2.3")

    return errors, warnings


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python scripts/validate_spec.py <docs/specs/at00xx.md>", file=sys.stderr)
        return 1
    path = Path(sys.argv[1])
    if not path.exists():
        print(f"ERROR: File not found: {path}", file=sys.stderr)
        return 1

    errors, warnings = validate(path)
    print(f"Validate Attendance spec: {path}")
    if warnings:
        print(f"\nWARNINGS ({len(warnings)}):")
        print("\n".join(warnings))
    if errors:
        print(f"\nERRORS ({len(errors)}) — sửa trước khi báo xong:")
        print("\n".join(errors))
        return 1
    print("\nPASS - khong co loi blocking.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
