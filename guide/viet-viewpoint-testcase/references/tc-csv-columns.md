# CSV Test Case — 14 cột (A–N)

Dùng khi mode `sheet` và user yêu cầu xuất **CSV** (không phải ghi trực tiếp Google Sheet TC_Scenario).

**Header:** hàng 8–9 = JP + EN; **data từ hàng 10**.

| Cột | JP | EN |
|-----|----|----|
| A | No. | No. |
| B | 機能名 | Features |
| C | サブ機能名 | Sub Features |
| D | テストケースタイトル | Test Case Title |
| E | 準備 | Preconditions |
| F | ステップ | Test Steps |
| G–H | (trống) | (trống) |
| I | 期待結果 | Expected Result |
| J–M | (trống) | (trống) |
| N | 優先度 | Priority |

## Hai biến thể file

- **Flat CSV** (`*_flat.csv` hoặc tương đương): 1 dòng/TC; Steps/Expected nối bằng ` / ` — mở Excel/LibreOffice không lệch cột.
- **Import CSV** (`*_import.csv`): giữ xuống dòng trong ô (quoted multiline) — import Google Sheets tại **A10**.

## Lưu ý

- Ô **F (Test Steps)** phải có `[DATA]` + `[STEPS]` theo [tc-automation-format.md](tc-automation-format.md); mỗi step dạng `auto  // diễn giải`.
- Ô **I (Expected)** dùng `[EXPECTED]`; mỗi assert dạng `auto  // diễn giải`.
- Flat CSV: nối bằng ` / ` nhưng **giữ** `key=value` và `//` (không chuyển thành văn xuôi thuần).
- Không dùng TSV khi cell có newline — dễ lệch cột.
