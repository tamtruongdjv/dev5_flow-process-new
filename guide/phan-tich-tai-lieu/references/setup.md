# Setup — phan-tich-tai-lieu

Member cùng role (Tester) cài skill là dùng được. Phần **prompt workflow** không cần cài thêm; script validate cần **Python 3**.

## Yêu cầu

| Thành phần | Bắt buộc? | Ghi chú |
|------------|-----------|---------|
| Python 3.9+ | Có (khi chạy validate) | `python` hoặc `python3` trên PATH; stdlib only |
| pip / npm | Không | Không phụ thuộc package ngoài |
| Google Sheets MCP | Không | Chỉ khi nguồn REQ là Sheet — map tool tại [req-sheet-format.md](req-sheet-format.md) / [config.md](config.md) mục 5 |
| Skill giai đoạn 2 | Không | Handoff sang `viet-viewpoint-testcase` khi cần viết VP/TC |

## Kiểm tra nhanh (từ thư mục skill)

```bash
# Windows
python scripts/validate_report.py scripts/fixtures/sample-study-pass.md --mode study

# macOS / Linux
python3 scripts/validate_report.py scripts/fixtures/sample-study-pass.md --mode study
```

Kỳ vọng: `[PASS]` · exit 0.

Chi tiết lệnh: [scripts/README.md](../scripts/README.md).

## Config

Đọc / chỉnh [config.md](config.md) (local convention). Không commit sheet ID, OAuth, token.

## Anti-PII

- Không paste tên/ID nhân viên thật, password vào example hay báo cáo mẫu.
- Worked example dùng module giả `AT00XX` — giữ pattern đó.
