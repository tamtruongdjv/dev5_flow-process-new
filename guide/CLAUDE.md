# dev5-flow-process — Hướng dẫn cho nhân sự BA/Dev/Test

Repo này lưu output từng bước của pipeline **BA (requirements) → Dev (investigation) →
Test (testcases)**, tổ chức theo ticket Redmine. Đọc file này trước khi build skill riêng
của bạn cho từng giai đoạn.

## 1. Cấu trúc repo

```
<sprint_version_name>/        ← tên sprint = tên version Redmine (vd 260821), không phải version id
  <redmine_ticket_id>/        ← tên folder = đúng số ticket, không kèm tên ticket
    requirements.md           ← BA ghi
    investigation.md          ← Dev ghi
    testcases.md              ← Test ghi
guide/                        ← thư mục này — hướng dẫn + skill dùng chung
  CLAUDE.md                   ← chính là file bạn đang đọc
  dev5-flow-scaffold/         ← skill dùng chung để ghi file vào đúng folder
  dev5-flow-report/           ← skill đọc trạng thái BA/Dev/Test + bug env, xuất báo cáo
```

Folder ticket được scaffold sẵn từ đầu sprint (root ticket, team Dev05, Prod Release = yes).
Nếu ticket của bạn chưa có folder, báo lại người quản lý sprint thay vì tự đoán.

## 2. Setup máy bạn (1 lần)

1. Cài `gh` CLI, chạy `gh auth login` bằng tài khoản GitHub **có quyền write** vào repo này.
   Kiểm tra: `gh auth status`.
2. Clone repo này về máy (hoặc chỉ cần biết `gh api` thao tác thẳng qua mạng — không bắt buộc
   phải giữ bản clone local để script hoạt động).
3. Copy folder `guide/dev5-flow-scaffold/` vào `~/.claude/skills/dev5-flow-scaffold/` trên máy bạn
   (thư mục skill của Claude Code là cục bộ từng máy, không tự đồng bộ). Nếu cũng muốn xem
   báo cáo tiến độ (xem mục 5), copy thêm `guide/dev5-flow-report/` vào
   `~/.claude/skills/dev5-flow-report/` — skill đó dot-source thẳng lib của scaffold nên cần
   có cả 2 folder trên máy bạn.

## 3. Cách skill riêng của bạn ghi output vào đúng folder

**Không** gọi sang skill khác — bước cuối trong `SKILL.md` của chính skill bạn đang xây chỉ
cần include thẳng script sau (giống cách các skill Redmine include `redmine-client.ps1`):

```powershell
~/.claude/skills/dev5-flow-scaffold/scripts/write-ticket-output.ps1 `
    -TicketId <id> `
    -FileName <ten-file-theo-stage-cua-ban> `
    -ContentPath <file-noi-dung-vua-sinh>
```

Script tự tìm đúng folder ticket, tự đọc `sha` hiện tại nếu file đã tồn tại (tránh ghi đè
mất nội dung người khác vừa cập nhật), rồi `gh api PUT` thẳng lên GitHub — không cần
`git add/commit/push` thủ công, không cần Redmine API key.

**`FileName` cố định theo stage — dùng đúng tên sau, đừng tự đặt tên khác:**

| Stage | FileName |
| --- | --- |
| BA | `requirements.md` |
| Dev | `investigation.md` |
| Test | `testcases.md` |

## 4. Lưu ý khi build skill riêng

- Đường dẫn tới `write-ticket-output.ps1` sẽ khác nhau tuỳ máy mỗi người (`~/.claude/skills/`
  map ra ổ đĩa/user khác nhau) — đừng hardcode path của người khác, dùng đúng path trên máy bạn.
- Nếu ticket của bạn chưa có folder (chưa được scaffold), chạy trước:
  `scripts/ensure-ticket-folder.ps1 -TicketId <id> -AutoCreate` (cần Redmine API key riêng,
  xem `dev5-flow-scaffold/CLAUDE.md`) — hoặc báo người quản lý sprint tạo giúp.
- Chi tiết đầy đủ về script/lib: xem `dev5-flow-scaffold/SKILL.md` và `dev5-flow-scaffold/CLAUDE.md`
  trong cùng thư mục `guide/`.

## 5. Xem báo cáo tiến độ (đọc, không ghi)

Skill `dev5-flow-report/` (cùng thư mục `guide/`) đọc trạng thái BA/Dev/Test của ticket
trong repo này (file nào đã có bên cạnh `.gitkeep`), đối chiếu Redmine, và tổng hợp thêm số
liệu bug môi trường test (BugFruit/BugDev/BugStg) kèm cảnh báo bug quá hạn xử lý. Không ghi
gì vào repo — chỉ đọc. Xem `dev5-flow-report/SKILL.md` để biết cách chạy theo sprint hoặc
theo 1 ticket.
