# Scripts — phan-tich-tai-lieu

Zero-deps (Python stdlib). Chạy từ **thư mục gốc skill** (`phan-tich-tai-lieu/`).

## validate_report.py

Kiểm tra báo cáo giai đoạn 1 đủ mục bắt buộc; Fail nếu lẫn Viewpoint/TC (giai đoạn 2).

```bash
python scripts/validate_report.py <file.md> --mode study|review-vp|delta
python scripts/validate_report.py <file.md> --mode study --depth quick
python scripts/validate_report.py - --mode delta   # đọc stdin
```

| Exit | Ý nghĩa |
|------|---------|
| 0 | Pass — đủ mục, không vi phạm scope |
| 1 | Fail — thiếu mục hoặc lẫn giai đoạn 2 |
| 2 | Lỗi IO / tham số |

Bắt buộc trước Done / handoff ([self-check.md](../references/self-check.md) mục D).

## Fixture tự kiểm

```bash
python scripts/validate_report.py scripts/fixtures/sample-study-pass.md --mode study
```

File mẫu Pass: `scripts/fixtures/sample-study-pass.md`.
