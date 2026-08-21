#!/usr/bin/env python3
"""Smoke test cho validate_translation_snapshot.py — chạy trước khi tin script."""
from __future__ import annotations

import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

import rules_loader  # noqa: E402
import validate_translation_snapshot as v  # noqa: E402

FIXTURES = Path(__file__).resolve().parent / "fixtures"


def test_bad_snapshot_fails() -> None:
    rc = v.main([str(FIXTURES / "bad_snapshot.txt")])
    assert rc == 1, "bad_snapshot.txt phải bị FAIL (exit 1)"


def test_good_snapshot_passes() -> None:
    rc = v.main([str(FIXTURES / "good_snapshot.txt")])
    assert rc == 0, "good_snapshot.txt phải PASS (exit 0)"


def test_bad_snapshot_catches_every_known_bug() -> None:
    raw = (FIXTURES / "bad_snapshot.txt").read_text(encoding="utf-8")
    findings = v.check_text(raw)
    # 8 rule trong TEXT_RULES đều phải bắt được ít nhất 1 lần trên fixture xấu này.
    assert len(findings) >= len(v.TEXT_RULES), (
        f"Chỉ bắt được {len(findings)} lỗi, kỳ vọng >= {len(v.TEXT_RULES)} "
        "(fixture bad_snapshot.txt phải chứa đủ mọi lỗi đã biết)."
    )


def test_rules_loader_reads_all_config_files() -> None:
    vocab = rules_loader.load_vocabulary()
    with_bad_regex = [e for e in vocab if e.get("bad_regex")]
    assert len(with_bad_regex) == len(v.TEXT_RULES), (
        "validate_translation_snapshot.TEXT_RULES phải build từ đúng số entry CÓ bad_regex trong "
        "vocabulary.json (entry tra-cứu-thuần như workform-nashi không có bad_regex, không tính vào "
        "đây — không hardcode rule riêng trong .py nữa)."
    )
    assert len(rules_loader.load_categories()) == 31, "Phải có đúng 31 category cố định."
    colors = rules_loader.load_colors()
    assert "hangmuc_header" in colors and "bang_pattern_groups" in colors
    fmt = rules_loader.load_format_rules()
    assert set(fmt["don_vi_options"]) == v.ALLOWED_DON_VI
    workform_entries = rules_loader.entries_by_category("workform")
    assert len(workform_entries) >= 10, "Phải gồm cả entry tra cứu (7 giá trị Workform) + entry dò lỗi cũ."
    lookup = rules_loader.workform_gloss_lookup()
    assert lookup["常勤"] == "常勤(Fulltime)"
    assert lookup["非常勤"] == "非常勤 (Parttime General)"


def test_fix_mode_auto_corrects_fixable_rules(tmp_path=None) -> None:
    import tempfile

    tmp_dir = Path(tempfile.mkdtemp())
    src = tmp_dir / "snap.txt"
    src.write_text("Có sẵn (không)\nGiờ tăng ca ban ngày\n", encoding="utf-8")
    rc = v.main(["--fix", str(src)])
    fixed = src.read_text(encoding="utf-8")
    assert "Có sẵn (không)" not in fixed, "'--fix' phải tự sửa 'Có sẵn (không)' -> 'Có sẵn'."
    assert "Giờ tăng ca" not in fixed, "'--fix' phải tự sửa 'Giờ tăng ca' -> 'OT'."
    assert rc == 0, "Sau khi fix hết các rule auto_fixable trong fixture nhỏ này, phải PASS (exit 0)."


def run_all() -> int:
    tests = [
        test_bad_snapshot_fails,
        test_good_snapshot_passes,
        test_bad_snapshot_catches_every_known_bug,
        test_rules_loader_reads_all_config_files,
        test_fix_mode_auto_corrects_fixable_rules,
    ]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"[PASS] {t.__name__}")
        except AssertionError as e:
            failed += 1
            print(f"[FAIL] {t.__name__}: {e}")
    if failed:
        print(f"\n{failed}/{len(tests)} test FAIL")
        return 1
    print(f"\nAll {len(tests)} tests PASS")
    return 0


if __name__ == "__main__":
    sys.exit(run_all())
