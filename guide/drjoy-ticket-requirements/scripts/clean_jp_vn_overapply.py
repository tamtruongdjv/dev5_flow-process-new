#!/usr/bin/env python3
"""Fix over-applied JP（VN） fragments from sync_req_to_sheet auto-replace."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Longest broken patterns first
FIXES: list[tuple[str, str]] = [
    ("失効（hết hiệu lực）済（đã hết hiệu lực）残数（số dư quỹ đã hết hiệu lực）", "失効済残数（số dư quỹ đã hết hiệu lực）"),
    ("失効（hết hiệu lực）後（sau khi hết hiệu lực）の休暇取得（nghỉ sau khi hết hiệu lực）", "失効後の休暇取得（nghỉ sau khi hết hiệu lực）"),
    ("失効（hết hiệu lực）後（sau khi hết hiệu lực）の使用（全体管理者のみ取得可能）（sử dụng sau hết hiệu lực — chỉ Admin FP12 All）", "失効後の使用（全体管理者のみ取得可能）（sử dụng sau hết hiệu lực — chỉ Admin FP12 All）"),
    ("失効（hết hiệu lực）済（đã hết hiệu lực）の休暇を消化する申請が含まれています。このまま承認（approve）してよろしいですか？", "失効済の休暇を消化する申請が含まれています。このまま承認してよろしいですか？"),
    ("有効（còn hiệu lực）期限（hạn hiệu lực）切れ（未失効（chưa hết hiệu lực））（hết hạn hiệu lực nhưng chưa 失効（hết hiệu lực））", "有効期限切れ（未失効（chưa hết hiệu lực））（hết hạn hiệu lực nhưng chưa 失効（hết hiệu lực））"),
    ("有効（còn hiệu lực）期限（hạn hiệu lực）前（trước hạn hiệu lực）", "有効期限前（trước hạn hiệu lực）"),
    ("有効（còn hiệu lực）期限（hạn hiệu lực）", "有効期限（hạn hiệu lực）"),
    ("有効（còn hiệu lực）期間中（trong khoảng hiệu lực）", "有効期間中（trong khoảng hiệu lực）"),
    ("直近の失効（hết hiệu lực）日数（số ngày hết hiệu lực gần nhất）", "直近の失効日数（số ngày hết hiệu lực gần nhất）"),
    ("失効（hết hiệu lực）設定（setting hết hiệu lực）", "失効設定（setting hết hiệu lực）"),
    ("失効（hết hiệu lực）済（đã hết hiệu lực）", "失効済（đã hết hiệu lực）"),
    ("失効（hết hiệu lực）後（sau khi hết hiệu lực）", "失効後（sau khi hết hiệu lực）"),
    ("失効（hết hiệu lực）分（phần quỹ đã hết hiệu lực）", "失効分（phần quỹ đã hết hiệu lực）"),
    ("基本（cơ bản）設定（setting cơ bản）", "基本設定（setting cơ bản）"),
    ("付与（cấp quỹ）分（quỹ cấp）", "付与分（quỹ cấp）"),
    ("対象月（tháng đối tượng）区分（phân loại tháng đối tượng）", "対象月区分（phân loại tháng đối tượng）"),
    ("対象月（tháng đối tượng）の判定基準", "対象月の判定基準"),
    ("期間申請（request theo khoảng ngày）された場合、データの出力単位（đơn vị export）", "期間申請された場合、データの出力単位（đơn vị export）"),
]


def clean(text: str) -> str:
    for bad, good in FIXES:
        text = text.replace(bad, good)
    # standalone 失効（hết hiệu lực） when used as verb — keep as 失効（hết hiệu lực） only if not part of compound
    return text


def main() -> int:
    paths = [
        ROOT / "docs/tickets/273663/requirements.md",
        ROOT / "docs/tickets/273541/requirements.md",
    ]
    for p in paths:
        t = clean(p.read_text(encoding="utf-8"))
        p.write_text(t, encoding="utf-8")
        print(f"cleaned {p.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
