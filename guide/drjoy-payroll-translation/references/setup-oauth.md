# Setup OAuth cho `scripts/apply_rich_text.py` (bold từng phần trong 1 cell)

`apply_rich_text.py` gọi trực tiếp Google Sheets API (không qua MCP) để ghi `textFormatRuns` —
việc MCP Google Sheets hiện có trong tổ chức **không hỗ trợ**. Vì gọi API trực tiếp, script cần
1 bộ OAuth client credentials **riêng**, khác với quyền MCP đang dùng cho phần còn lại của skill.

**Chỉ cần làm 1 lần** (credentials tái dùng được cho mọi ticket sau, không phải làm lại mỗi lần).
Nếu máy bạn đã từng chạy `apply_rich_text.py` (của skill này hoặc skill khác dùng cùng kỹ thuật)
và có sẵn `credentials.json` + `token-sheets.json`, **bỏ qua bước này** — script tự tìm và dùng lại
(xem `resolve_credential_paths()` trong `apply_rich_text.py`).

## Bước 1 — Tạo OAuth client trên Google Cloud Console

1. Vào [Google Cloud Console](https://console.cloud.google.com/) → chọn/tạo 1 project.
2. Bật 2 API: **Google Sheets API** và **Google Drive API** (menu "APIs & Services" → "Enable APIs
   and Services" → tìm tên, bấm Enable cho từng cái).
3. Vào "APIs & Services" → "Credentials" → "Create Credentials" → "OAuth client ID".
4. Application type chọn **"Desktop app"** (không phải Web application — script chạy local, dùng
   `flow.run_local_server`).
5. Đặt tên bất kỳ (ví dụ "drjoy-payroll-translation-local"), bấm Create.
6. Bấm "Download JSON" — file này chính là `credentials.json` cần dùng ở bước 2.

> Nếu Cloud Console yêu cầu cấu hình "OAuth consent screen" trước khi tạo được client ID: chọn
> "External" (hoặc "Internal" nếu tài khoản dùng Google Workspace của công ty), điền tên app bất kỳ,
> thêm chính email Google của bạn vào "Test users" — không cần app được Google duyệt công khai vì
> chỉ dùng cho chính bạn.

## Bước 2 — Đặt file credentials

Đặt file JSON vừa tải về, đổi tên đúng `credentials.json`, vào **1 trong 2 vị trí** (script tự dò
theo thứ tự ưu tiên, xem `resolve_credential_paths()`):

1. `<gốc repo>/scripts/credentials.json` — dùng chung nếu repo đã có skill khác cũng cần OAuth
   Sheets (ví dụ `drjoy-ticket-requirements`), không cần tạo credentials riêng cho mỗi skill.
2. `<thư-mục-skill-này>/scripts/credentials.json` — dùng riêng nếu không có/không muốn dùng chung.

## Bước 3 — Chạy lần đầu để lấy token

Chạy thử 1 lệnh bất kỳ của `apply_rich_text.py` (ví dụ với 1 cell test):

```bash
python scripts/apply_rich_text.py <spreadsheet_id> --range "Sheet1!A1" --text "test **bold** text"
```

Lần đầu chạy sẽ tự mở browser xin quyền đăng nhập Google (chọn đúng account có quyền truy cập
spreadsheet đích) → sau khi đồng ý, script tự lưu `token-sheets.json` cạnh `credentials.json` — từ
lần sau không cần đăng nhập lại (script tự refresh token, trừ khi bạn revoke quyền truy cập trên
Google Account).

## Lưu ý an toàn

- **Không commit `credentials.json`/`token-sheets.json` vào git/hub** — cả 2 file đều là credential
  thật, đã bị loại trừ theo `.gitignore` ở gốc repo. Nếu vô tình thấy 2 file này trong 1 PR/commit,
  dừng lại, không merge, báo người quản lý hub.
- Mỗi người dùng skill này tự tạo OAuth client riêng của mình (không cần xin lại của người khác) —
  phạm vi quyền chỉ giới hạn Sheets/Drive theo scope đã khai trong `apply_rich_text.py`
  (`SCOPES`), không truy cập gì khác ngoài spreadsheet mà chính bạn mở quyền.
