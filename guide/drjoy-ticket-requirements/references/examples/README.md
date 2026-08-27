# Examples — mẫu format REQ / Q&A / Bug

> Snippet **self-contained** trong gói skill. Không thay template đầy đủ (`requirements-template.md`, `qa-template.md`, `bug-template.md`).

| File | Nội dung | Dùng khi |
| ---- | -------- | -------- |
| [`good-req-snippet.md`](good-req-snippet.md) | 1 hàng REQ HTML: header MH bold, Hiện tại/Update, 2 option, tên file | Mode A — format Description |
| [`good-qa-snippet.md`](good-qa-snippet.md) | 2 câu Q JP + VN: ngắt dòng, kính ngữ, không tiếng Anh chen | Mode A — tab `2b` |
| [`good-bug-report-snippet.md`](good-bug-report-snippet.md) | 1.1 + 1.2 Bug: mỗi ý một hàng Sheet, không `**` | Mode A Bug — `1.VN_Report` |

**Validate trước handoff:**

```bash
python scripts/validate_requirements.py docs/tickets/{id}/requirements.md
python scripts/validate_qa.py docs/tickets/{id}/qa-proposed.md
```

Fixture test validator: `scripts/fixtures/good_requirements.md`, `bad_requirements.md`.
