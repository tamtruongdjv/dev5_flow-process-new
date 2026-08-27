#!/usr/bin/env python3
"""Smoke tests for validate_requirements.py"""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_requirements import check_bullet_capitalization, validate  # noqa: E402

FIX = Path(__file__).resolve().parent / "fixtures"

REQ_SKELETON = """## 1. Requirements

<table>
<tbody>
<tr>
<td>1</td>
<td><strong>AT0000</strong><br><strong>Hiện tại:</strong> {desc}<br><strong>Update:</strong> sửa.</td>
<td>High</td><td>Approved</td><td></td><td>2026-08-13</td>
</tr>
</tbody>
</table>

## 2. Reference Documents

<table><tbody></tbody></table>
"""


def main() -> int:
    ok = True

    good_e, good_w = validate(FIX / "good_requirements.md")
    if good_e:
        print("FAIL: good_requirements should have 0 errors:", good_e)
        ok = False
    else:
        print("OK: good_requirements PASS", f"warnings={len(good_w)}")

    bad_e, _ = validate(FIX / "bad_requirements.md")
    if not bad_e:
        print("FAIL: bad_requirements should have errors")
        ok = False
    else:
        print("OK: bad_requirements caught", len(bad_e), "errors")

    # ---------------------------------------------------------------- so viet chu "mot"
    # (BA review 2026-08-13: rule cu chi bat Hai|Ba|Bon|Nam|Sau, bo sot "mot" —
    # loi that #272614 "export mot file Excel" lot qua 2 lan review truoc khi bi BA bat.)
    with tempfile.TemporaryDirectory() as td:
        p_mot = Path(td) / "mot.md"
        p_mot.write_text(REQ_SKELETON.format(desc="export một file Excel cho mỗi user"), encoding="utf-8")
        errs, _ = validate(p_mot)
        if any("chữ số" in e and "một file" in e for e in errs):
            print("OK: bat dung 'một file' — loi that #272614, truoc do rule bo sot")
        else:
            print("FAIL: khong bat duoc 'một file' — regression cua loi #272614")
            ok = False

        # "một" dung nhu mao tu/dai tu (khong phai so luong) -> KHONG duoc bao loi nham
        p_ok = Path(td) / "mot-ok.md"
        p_ok.write_text(REQ_SKELETON.format(desc="áp dụng một cách nhất quán cho một số trường hợp"), encoding="utf-8")
        errs_ok, _ = validate(p_ok)
        if any("chữ số" in e for e in errs_ok):
            print("FAIL: bao loi nham voi 'một cách' / 'một số' — khong phai so luong")
            ok = False
        else:
            print("OK: 'một cách' / 'một số' khong bi bao loi nham (khong phai so luong)")

    # ---------------------------------------------------------------- BA review 2026-08-14 (#272614)
    with tempfile.TemporaryDirectory() as td:
        p1 = Path(td) / "cum1.md"
        p1.write_text(
            REQ_SKELETON.format(desc="vị trí, style, text mô tả dùng lại đúng như option workpattern đang chạy"),
            encoding="utf-8",
        )
        errs1, _ = validate(p1)
        if any("tương tự như option" in e for e in errs1):
            print("OK: bat dung 'dùng lại đúng như' — cum khong tu nhien trong spec")
        else:
            print("FAIL: khong bat duoc 'dùng lại đúng như'")
            ok = False

        p2 = Path(td) / "cum2.md"
        p2.write_text(
            REQ_SKELETON.format(desc="Giữ hay đặt lại giá trị 出力単位 khi đổi 帳票種別 rồi quay lại"),
            encoding="utf-8",
        )
        errs2, _ = validate(p2)
        if any("giữ nguyên hay đặt lại" in e for e in errs2):
            print("OK: bat dung 'Giữ hay đặt lại giá trị' — cum kho hieu")
        else:
            print("FAIL: khong bat duoc 'Giữ hay đặt lại giá trị'")
            ok = False

        p3 = Path(td) / "equal-lower.md"
        p3.write_text(
            REQ_SKELETON.format(desc="Tên file khi download = năm_tên bệnh viện_tên loại report"),
            encoding="utf-8",
        )
        errs3, _ = validate(p3)
        if any("Viết hoa" in e and "=" in e for e in errs3):
            print("OK: bat thieu viet hoa sau dau '='")
        else:
            print("FAIL: khong bat duoc thieu viet hoa sau dau '='")
            ok = False

        p3ok = Path(td) / "equal-upper.md"
        p3ok.write_text(
            REQ_SKELETON.format(desc="Tên file khi download = Năm_tên bệnh viện_tên loại report"),
            encoding="utf-8",
        )
        errs3ok, _ = validate(p3ok)
        if any("=" in e for e in errs3ok):
            print("FAIL: bao loi nham khi da viet hoa dung sau dau '='")
            ok = False
        else:
            print("OK: da viet hoa dung sau dau '=' -> khong bi bao loi nham")

    # ---------------------------------------------------------------- BA review 2026-08-17 (#269855)
    # 1 REQ anh huong nhieu man -> moi man 1 dong <strong> rieng, khong gop dau phay
    with tempfile.TemporaryDirectory() as td:
        p_comma = Path(td) / "multi-screen-comma.md"
        p_comma.write_text(
            REQ_SKELETON.format(desc="mo ta").replace(
                "<td><strong>AT0000</strong><br><strong>Hiện tại:</strong>",
                "<td><strong>AT0001, AT0000 出勤簿</strong><br><strong>Hiện tại:</strong>",
            ),
            encoding="utf-8",
        )
        errs_comma, _ = validate(p_comma)
        if any("tiêu đề gộp nhiều mã màn" in e for e in errs_comma):
            print("OK: bat dung tieu de gop nhieu ma man bang dau phay — loi that #269855")
        else:
            print("FAIL: khong bat duoc tieu de gop nhieu ma man bang dau phay")
            ok = False

        p_multi_ok = Path(td) / "multi-screen-ok.md"
        p_multi_ok.write_text(
            REQ_SKELETON.format(desc="mo ta").replace(
                "<td><strong>AT0000</strong><br><strong>Hiện tại:</strong>",
                "<td><strong>AT0001 出勤簿</strong><br><strong>AT0000 TOP 出勤簿</strong><br><strong>Hiện tại:</strong>",
            ),
            encoding="utf-8",
        )
        errs_multi_ok, _ = validate(p_multi_ok)
        if any("Bold không hợp lệ" in e or "tiêu đề gộp" in e for e in errs_multi_ok):
            print("FAIL: bao loi nham khi 2 man da tach dung 2 dong <strong> rieng")
            ok = False
        else:
            print("OK: 2 man tach dung 2 dong <strong> rieng -> khong bi bao loi nham")

    # ---------------------------------------------------------------- BA review 2026-08-18 (#273969)
    # check_bullet_capitalization dung str.islower() thay vi regex range [a-zà-ỹ] —
    # range cu bao "Đ" (U+0110) la chu thuong vi no nam giua "à"/"ỹ" theo code point,
    # bao sai voi MOI bullet bat dau bang "Đã"/"Được"/"Đề"...
    dd_warns = check_bullet_capitalization("1", "• Đã xác nhận qua code<br>• Được duyệt<br>• Đề xuất")
    if dd_warns:
        print("FAIL: bullet bat dau bang 'Đã'/'Được'/'Đề' bi bao sai la chua viet hoa —", dd_warns)
        ok = False
    else:
        print("OK: bullet bat dau bang chu hoa 'Đ' khong bi bao sai")

    lower_warns = check_bullet_capitalization("1", "• đã xác nhận qua code")
    if not lower_warns:
        print("FAIL: bullet bat dau bang chu thuong that ('đã') phai bi bao loi")
        ok = False
    else:
        print("OK: bullet bat dau bang chu thuong that van bi bat dung")

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
