#!/usr/bin/env python3
"""Smoke test cho diacritics_check.py — dùng lại đúng các lỗi gõ dấu thật đã gặp ở ticket thực tế
(giởa/giỏa->giữa, chua->chưa, quy đỏi->quy đổi) để đảm bảo generalize đúng, không chỉ whitelist hẹp."""
from __future__ import annotations

import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass

sys.path.insert(0, str(Path(__file__).resolve().parent))

import diacritics_check as dc  # noqa: E402


def test_deaccent_maps_same_tone_family_variants_to_same_skeleton() -> None:
    # ỏ/ổ (đều họ o/ô) phải cùng khung chữ với "đối"/"đổi" (lỗi thật: "quy đỏi" thay vì "quy đổi").
    assert dc.deaccent("đỏi") == dc.deaccent("đổi") == "doi"


def test_horn_merged_skeleton_catches_u_o_horn_confusion() -> None:
    # Lỗi thật: "giữa" (ư, họ u) bị gõ nhầm thành "giờa"/"giỏa" (ơ, họ o) — khác khung chữ deaccent
    # thường nhưng phải cùng khung chữ "gộp móc" (horn-merged).
    assert dc.deaccent_horn_merged("giữa") == dc.deaccent_horn_merged("giờa") == "giHa"


def test_catches_known_real_typos_not_in_any_whitelist() -> None:
    cases = [
        ("giởa nghỉ rút ngắn giờ nuôi con", "giữa"),
        ("chua xác nhận rõ gán vào category", "chưa"),
        ("cách quy đỏi daytype giữa bệnh viện", "đổi"),
    ]
    for text, expected_suggestion in cases:
        findings = dc.check_diacritics(text)
        assert findings, f"Phải bắt được lỗi gõ dấu trong: {text!r}"
        assert any(expected_suggestion in f for f in findings), (
            f"Gợi ý phải nhắc đến {expected_suggestion!r}, thực tế: {findings}"
        )


def test_correct_text_has_no_findings() -> None:
    text = "Điều kiện tính lương giống nhau giữa nghỉ rút ngắn giờ nuôi con và Parttime, chưa xác nhận rõ."
    findings = dc.check_diacritics(text)
    assert findings == [], f"Câu đúng dấu không được có finding, thực tế: {findings}"


def test_word_already_in_wordlist_is_not_flagged() -> None:
    wordlist = ["giữa", "chưa", "đổi"]
    findings = dc.check_diacritics("giữa chưa đổi", wordlist=wordlist)
    assert findings == []


def run_all() -> int:
    tests = [
        test_deaccent_maps_same_tone_family_variants_to_same_skeleton,
        test_horn_merged_skeleton_catches_u_o_horn_confusion,
        test_catches_known_real_typos_not_in_any_whitelist,
        test_correct_text_has_no_findings,
        test_word_already_in_wordlist_is_not_flagged,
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
