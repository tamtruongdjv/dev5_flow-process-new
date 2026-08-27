# Checklist trước khi báo xong (handoff)

> **Không thêm rule mới.** File này chỉ **gom thứ tự bước** đã có trong `SKILL.md` + sync/validate docs — dùng lúc gần kết thúc Mode A/B để khỏi quên bước.
> Chi tiết từng bước: `SKILL.md` (Preview Gate, Mode A/B, Dual-file, Q&A validate).

## Dev — Mode A (gen mới)

| # | Kiểm | Cách kiểm |
| - | ----- | --------- |
| 1 | Đã Preview Gate → BA OK trước khi ghi file | Chat có「OK」/ tương đương; **chưa** Write/sync trước OK |
| 2 | `requirements.md` + `qa-proposed.md` đã ghi đúng ticket | Path `docs/tickets/{id}/` |
| 3 | Terminology / writing / accuracy | Đã đọc 5 file bắt buộc; `validate_requirements.py` |
| 4 | Q&A JP pass validator | `python scripts/validate_qa.py docs/tickets/{id}/qa-proposed.md` |
| 5 | Sync REQ + Reference lên `1.REQ` | `python scripts/sync_req_to_sheet.py {id}` — phải thấy dòng khớp `.md` |
| 6 | Đối chiếu độc lập (khuyến nghị) | `python scripts/check_md_sheet_sync.py {id}` |
| 7 | Ghi Q&A lên `2b` / `2.Q&A` + tô đỏ High | Theo `investigation-qa-sync.md` + `color_qa_priority.py {id}` |
| 8 | Cổng chất lượng router | ERROR = 0 (`ticket-type-router.md` §4) |

## Dev — Mode B (áp Q&A)

| # | Kiểm | Cách kiểm |
| - | ----- | --------- |
| 1 | Chỉ áp Q Resolved/Done; bỏ New/Doing/Rejected | Đọc Sheet / `qa-proposed.md` |
| 2 | Preview Gate → BA OK trước khi ghi | Giống Mode A |
| 3 | Không đụng「Hiện tại」; không sửa REQ ngoài phạm vi Q | Diff preview đã gửi BA |
| 4 | Validate `.md` | `validate_requirements.py` |
| 5 | Sync đúng guard | REQ đã Approved đổi → `--update-col yyyy/mm/dd --allow-req <id>…`; chưa từng Approved → **không** tạo cột Update |
| 6 | Hash lệch sau Edit tool | `--ack-ba-edit` khi đã tự đối chiếu (xem `SKILL.md` Mode B) |
| 7 | Đọc lại Sheet khớp | Sync in khớp `.md` hoặc `check_md_sheet_sync.py` |

## Bug — Mode A (`1.VN_Report`)

| # | Kiểm | Cách kiểm |
| - | ----- | --------- |
| 1 | Đọc `bug-template.md` trước khi viết | Format hàng Sheet, không `**`, mỗi ý một hàng |
| 2 | Mode A chỉ 1.1 + 1.2 (+ 1.3/2 khi có căn cứ) | **Không** auto 3.x / 4 |
| 3 | Backup `bug-report.md` khớp Sheet | Repo + Sheet cùng nội dung cuối |
| 4 | Không dùng thuật ngữ nội bộ skill trên Sheet | vd. không「Không hỏi」,「workaround」 |

## Smoke test skill (khi sửa scripts)

```bash
python scripts/run_all_tests.py
```
