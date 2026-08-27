# Config mẫu (BA / máy khác)

Copy các giá trị dưới vào ghi chú phiên làm việc hoặc env local. **Không** commit token / path máy cá nhân.

| Key | Mặc định (tương đối) | Ghi chú |
| --- | -------------------- | ------- |
| `TICKET_DIR` | `docs/tickets/{redmine-id}` | REQ, `qa-proposed.md`, meta ticket |
| `SPEC_DIR` | `docs/specs` | SRS master — **chỉ sửa khi BA lệnh Merge/Update spec** |
| `WEB_SRC` | workspace `web-drjoy` | Grep FE khi chưa có SRS |
| `BE_SRC` | workspace `service-attendance` | Grep BE rule |
| `REDMINE_BASE` | `https://redmine.famishare.jp/issues/` | Ticket URL — đổi nếu môi trường khác |
| `WEB_MOBILE_SHEET_ID` | `1HGebVwdVWZqATRCAI1flk08__jgbB5PadlGwjNXnsyU` | Sheet mapping Web↔Mobile — **đọc live mỗi lần** |
| `WEB_MOBILE_SHEET_GID` | `1978337948` | Tab `各機能担当チーム詳細_Màn hình phụ trách` |
| `INVESTIGATION_SHEET` | URL gắn trên Redmine ticket | Investigation per ticket — **khác nhau theo ticket** |
| `GENSPEC_SKILL` | `drjoy-attendance-ba` | Màn chưa có SRS → báo BA GenSpec |

**Sheet Web↔Mobile (tham chiếu):**

`https://docs.google.com/spreadsheets/d/{WEB_MOBILE_SHEET_ID}/edit?gid={WEB_MOBILE_SHEET_GID}`

**Investigation:** lấy từ custom field / mô tả Redmine ticket — **không** hard-code 1 URL chung.

**Spreadsheet per ticket:** tạo `docs/tickets/{redmine-id}/sheet.json`:

```json
{"spreadsheet_id": "..."}
```

Script `sync_req_to_sheet.py` **chỉ** đọc file này — không hardcode ticket ID trong script.

**MCP (tùy chọn, không bắt buộc để chạy skill):**

| MCP | Việc |
| --- | ---- |
| Redmine | Đọc ticket, comment, attachment |
| Google Drive / Sheets | Đọc/ghi Investigation tab **`1.REQ`** + **`2b`**, Bug `1.VN_Report`, mapping live |

Không có MCP: BA paste nội dung ticket + export Sheet; agent vẫn gen `requirements.md` + draft Q&A vào `qa-proposed.md` — BA tự ghi Sheet（`1.REQ` + Q&A）.

## Scripts（trong skill `scripts/`）

| Script | Việc |
| ------ | ---- |
| `validate_requirements.py` | Validate `requirements.md` trước sync / handoff |
| `test_validate_requirements.py` | Smoke test validator |
| `sync_req_to_sheet.py` | Sync REQ + mục 2 Reference → tab **`1.REQ`**（partial bold + căn giữa MIDDLE） |
| `fix_req_format.py` | Sửa bold / Q# trong 備考 / sort priority（tùy chọn） |
| `clean_jp_vn_overapply.py` | Sửa JP（VN）bị auto-annotate sai |

**Chạy từ repo**（script tự tìm `docs/tickets/`）:

```bash
python skill-package/drjoy-ticket-requirements/scripts/validate_requirements.py docs/tickets/{id}/requirements.md
python skill-package/drjoy-ticket-requirements/scripts/sync_req_to_sheet.py {ticket_id}
```

**OAuth Google Sheets**（sync）: đặt `credentials.json` cạnh script hoặc trong `scripts/` repo; token lưu `token-sheets.json`. **Không commit** credential/token.

Skill path local: `.cursor/skills/drjoy-ticket-requirements/`  
Hub: `roles/comtor-ba/<ten.ho>/drjoy-ticket-requirements/`
