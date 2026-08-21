#!/usr/bin/env python3
"""Fix REQ format: bold only title/Hiện tại/Update; clear Q# from 備考; sort High before Normal."""
import re
import sys
from pathlib import Path

PRIORITY_ORDER = {"High": 0, "Normal": 1, "Low": 2}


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
                title = m.group(1)
                rest = re.sub(r"</?strong>", "", p[m.end() :])
                out.append(title + rest)
            else:
                out.append(re.sub(r"</?strong>", "", p))
        else:
            out.append(re.sub(r"</?strong>", "", p))
    return "".join(out)


def parse_rows(text: str) -> list[dict]:
    rows = []
    for m in re.finditer(
        r"<tr>\s*<td[^>]*>(\d+)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>\s*</tr>",
        text,
        re.S,
    ):
        rid, desc, pri, status, notes, date = m.groups()
        rows.append(
            {
                "id_old": rid.strip(),
                "desc": desc.strip(),
                "priority": pri.strip(),
                "status": status.strip(),
                "notes": notes.strip(),
                "date": date.strip(),
                "raw": m.group(0),
            }
        )
    return rows


def strip_q_refs(text: str) -> str:
    text = re.sub(r"（Q\d+[^）]*）", "", text)
    text = re.sub(r"\(Q\d+[^)]*\)", "", text)
    text = re.sub(r"REQ#\d+", "REQ liên quan", text)
    return text


def html_to_sheet(desc_html: str) -> str:
    s = strip_inner_strong(desc_html)
    s = re.sub(r"<strong>(.*?)</strong>", r"\1", s, flags=re.S)
    s = re.sub(r"<code>(.*?)</code>", r"\1", s, flags=re.S)
    s = re.sub(r"&nbsp;", " ", s)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    return strip_q_refs(s.strip())


def notes_for_sheet(notes_html: str) -> str:
    """Remove Q# refs; strip HTML."""
    s = re.sub(r"</?strong>", "", notes_html)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"\bQ\d+(?:\s*,\s*Q\d+)*\b", "", s)
    s = re.sub(r"\n{3,}", "\n\n", s).strip()
    return s


def rebuild_row(new_id: int, row: dict) -> str:
    desc = strip_q_refs(strip_inner_strong(row["desc"]))
    notes = notes_for_sheet(row["notes"])
    notes_td = notes.replace("\n", "<br>") if notes else ""
    return f"""<tr>
<td width="4%" style="width:4%; white-space:nowrap; vertical-align:top">{new_id}</td>
<td width="58%" style="width:58%; vertical-align:top">{desc}</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:top">{row['priority']}</td>
<td width="10%" style="width:10%; white-space:nowrap; vertical-align:top">{row['status']}</td>
<td width="12%" style="width:12%; vertical-align:top">{notes_td}</td>
<td width="8%" style="width:8%; white-space:nowrap; vertical-align:top">{row['date']}</td>
</tr>"""


def process_file(path: Path) -> tuple[str, list[list[str]]]:
    text = path.read_text(encoding="utf-8")
    rows = parse_rows(text)
    if not rows:
        return text, []

    rows.sort(key=lambda r: (PRIORITY_ORDER.get(r["priority"], 9), int(r["id_old"])))

    tbody_start = text.find("<tbody>")
    tbody_end = text.find("</tbody>")
    if tbody_start == -1 or tbody_end == -1:
        return text, []

    new_rows_html = "\n".join(rebuild_row(i + 1, r) for i, r in enumerate(rows))
    new_text = text[: tbody_start + len("<tbody>\n")] + new_rows_html + "\n" + text[tbody_end:]

    sheet_rows = [
        [
            str(i + 1),
            html_to_sheet(r["desc"]),
            "",
            r["priority"],
            r["status"],
            notes_for_sheet(r["notes"]),
            r["date"],
        ]
        for i, r in enumerate(rows)
    ]
    return new_text, sheet_rows


if __name__ == "__main__":
    p = Path(sys.argv[1])
    new_text, sheet_rows = process_file(p)
    p.write_text(new_text, encoding="utf-8")
    out = p.parent / "1req-sheet-cols.json"
    import json

    out.write_text(json.dumps(sheet_rows, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Updated {p} — {len(sheet_rows)} REQ rows")
