---
name: dev5-flow-report
description: >-
  Báo cáo trạng thái pipeline BA (requirements.md) → Dev (investigation.md) → Test
  (testcases.md) đọc trực tiếp từ repo GitHub dev5-flow-process (dr-joy/dev5-flow-process),
  đối chiếu thêm Redmine (subject, status, assignee, due date). Hỗ trợ báo cáo theo cả
  sprint (toàn bộ ticket trong 1 sprint) và theo 1 ticket đơn lẻ. Dùng khi user hỏi tiến
  độ pipeline BA/Dev/Test, ticket nào đã xong bước nào, sprint nào còn thiếu requirements/
  investigation/testcases, hoặc muốn báo cáo dev5-flow-process.
---

# Dev5 Flow Report

**Một việc:** đọc (không ghi) trạng thái từng bước BA/Dev/Test của ticket trong repo
`dr-joy/dev5-flow-process`, tổng hợp thành báo cáo Markdown.

Đây là skill **đọc**, khác với [dev5-flow-scaffold](../dev5-flow-scaffold/SKILL.md) (tạo
folder) và các skill BA/Dev/Test tương lai (ghi nội dung). Xem `guide/CLAUDE.md` trong
repo để hiểu toàn bộ pipeline trước khi dùng skill này.

## Cách xác định "stage đã xong"

Mỗi ticket có `.gitkeep` từ lúc scaffold. Một stage được tính là **Xong** khi file đúng
tên tồn tại bên cạnh `.gitkeep`:

| Stage | FileName |
| --- | --- |
| BA | `requirements.md` |
| Dev | `investigation.md` |
| Test | `testcases.md` |

**Giới hạn:** chỉ xét sự tồn tại của file, không đọc/đánh giá nội dung bên trong có đầy đủ
hay không. Nếu user cần chi tiết nội dung 1 stage cụ thể, đọc trực tiếp file đó qua GitHub
MCP (`get_file_contents`) thay vì suy diễn từ báo cáo này.

## 2 cách dùng

### 1. Báo cáo cả sprint

```powershell
scripts/report-sprint.ps1 -Sprint 260821
```

- `Sprint` = đúng tên folder sprint trong repo (= tên version Redmine, vd `260821`),
  không phải version id.
- Liệt kê **toàn bộ ticket đang có folder** trong `<Sprint>/` (nguồn = repo, không phải
  Redmine) — ticket chưa được scaffold sẽ không xuất hiện.
- Mặc định đối chiếu Redmine (subject/status/assigned_to/due_date) qua từng `issues/<id>.json`
  — thêm `-NoRedmine` nếu chỉ cần trạng thái file, không cần Redmine API key.
- Mặc định thêm **block bug môi trường test** (BugFruit/BugDev/BugStg, tổng cho cả team —
  không gắn theo từng ticket, xem giải thích bên dưới). Đổi team bằng `-Team DEV08` (mặc
  định `DEV05`); tắt block này bằng `-NoBugSummary` nếu không cần hoặc muốn chạy nhanh hơn.
- In bảng tóm tắt ra console + ghi file `data/reports/<Sprint>.md`.

## Block bug môi trường test (BugFruit/BugDev/BugStg)

Redmine **không lưu quan hệ bug ↔ ticket feature**, nên số liệu này là **tổng của cả team
trong sprint**, hiển thị riêng bên dưới bảng ticket — không phải 1 cột theo từng ticket.

- Phân loại theo subject (dùng chung quy ước với `classify-issue.ps1` của `redmine-kit`):
  subject chứa `BugFruit` / `BugDev` / `BugStg` (không phân biệt hoa thường). Bug tracker
  không khớp cả 3 (vd Bug Master lên production) được đếm riêng ở dòng "Bug tracker khác",
  **không** tính vào bảng.
- **Log mới** = `created_on` nằm trong khoảng thời gian sprint. Sprint **không có
  `start_date`** trên Redmine (field luôn null) — script tự suy `start` = `due_date` của
  version liền trước (theo `due_date`, cùng project) **+ 1 ngày**; `end` = `due_date` của
  chính sprint đó. Version đầu tiên (không có version liền trước) → không tự đoán, báo rõ
  lý do và bỏ qua block bug thay vì đoán sai.
- **Đang tồn** = trong số bug log mới đó, status chưa `is_closed` (tra qua
  `/issue_statuses.json`, không đoán theo tên status).
- Đổi project Redmine bằng `-Project <identifier>` nếu sprint không thuộc `drjoy_vn`
  (mặc định).

### Cảnh báo bug quá hạn xử lý

Trong số bug "đang tồn", bug nào đã quá **2 ngày làm việc** (không tính Thứ 7/Chủ nhật, đổi
bằng `-StaleBusinessDays`) kể từ `created_on` mà **status vẫn chưa `Closed` (is_closed) và
cũng chưa `Resolved`** thì bị liệt kê riêng thành 1 bảng cảnh báo — cả trên console (in màu
vàng) lẫn trong file `.md` (mục `### CANH BAO...`), kèm ID, status hiện tại, số ngày làm
việc đã qua, ngày log, subject và link Redmine. Không đếm và ẩn — luôn nêu rõ từng bug để
người đọc biết cái nào cần xử lý ngay.

### 2. Báo cáo 1 ticket đơn lẻ

```powershell
scripts/report-ticket.ps1 -TicketId 263411
```

- Tự tìm folder ticket ở bất kỳ sprint nào (dùng `Find-Dev5TicketFolder` — không cần biết
  trước sprint).
- Không tìm thấy → báo ticket chưa được scaffold, gợi ý chạy `dev5-flow-scaffold`
  (`ensure-ticket-folder.ps1 -TicketId <id> -AutoCreate`) trước.
- Ghi file `data/reports/ticket-<id>.md`.

## Chất lượng / Hiệu suất (Rework) — `-CheckQuality`

Bổ sung **thêm 1 góc nhìn khác** với phần pipeline BA/Dev/Test ở trên: pipeline chỉ trả lời
"đã làm đến bước nào", còn `-CheckQuality` trả lời "làm có tốn công sửa lại nhiều không, sửa
lại vì bug gì, ai đang gánh nhiều nhất". Dùng khi user hỏi rework ratio, ticket nào hay bị
sửa lại, chất lượng/hiệu suất ticket kiểu đánh giá release.

```powershell
scripts/report-ticket.ps1 -TicketId 265139 -CheckQuality
scripts/report-sprint.ps1 -Sprint 260821 -CheckQuality
```

- **Rework Ratio** = tổng giờ activity `Bug Fix` (cả dev lẫn test, log ở bất kỳ subtask nào)
  chia cho **tổng giờ đã log trên toàn bộ cây subtask** của ticket (đệ quy nhiều cấp, không
  chỉ 1 cấp con — khác `Get-RedmineTimeEntriesForIssueTree` của `redmine-kit` chỉ lấy 1 cấp).
  Dùng đúng tổng giờ thật (khớp `total_spent_hours` Redmine) làm mẫu số — **không** dùng theo
  cách 1 số sheet RCA baseline đang cộng thiếu hoạt động (vd "FRS Creation" không map vào
  cột nào) khiến ratio bị tính sai lệch.
- Ngưỡng mặc định **10%** (`-ReworkThresholdPercent`), theo đúng quy ước team đang dùng
  trong sheet baseline RCA (mục "Rework Ratio > 10%").
- Ticket-level: liệt kê từng bug (tracker `Bug`) phát sinh trong cây, giờ fix + người log
  giờ đó — để trả lời "bug tập trung ở dev/tester nào".
- Sprint-level (`report-sprint.ps1 -CheckQuality`): chạy quality check cho **từng ticket có
  folder trong sprint**, tổng hợp thành 1 bảng sort theo Rework % giảm dần + cảnh báo ticket
  vượt ngưỡng — tương đương 1 bản đánh giá chất lượng/hiệu suất theo release.
- **Cảnh báo hiệu năng**: mỗi ticket cần duyệt đệ quy toàn bộ subtask con rồi gọi Redmine lấy
  time entries cho từng subtask — 1 ticket cỡ trung bình (~30-40 subtask) mất vài chục giây.
  Ở cấp sprint, tổng thời gian chạy tỉ lệ với số ticket trong sprint (có thể vài phút) — nên
  ưu tiên dùng cho sprint đã đóng/gần release, không chạy liên tục cho sprint đang mở.
- Không tự điền lại cột `Primary Cause`/`Summary Reason` trên sheet RCA (đó là việc của
  `redmine-analytics`/người dùng) — script chỉ tính số liệu và liệt kê bug để tham khảo.

## Sau khi chạy xong

Luôn trình bày lại bảng cho user trong chat (không chỉ nói "đã ghi file") — dùng đúng số
liệu tổng (Hoàn tất / Đang làm / Chưa bắt đầu) script đã in ra, và nêu rõ ticket nào bị
bỏ qua vì lỗi tra Redmine (nếu có, đừng im lặng bỏ qua).

## Shared lib

`scripts/lib/dev5-flow-git-report.ps1` dot-source thẳng
`~/.claude/skills/dev5-flow-scaffold/scripts/lib/dev5-flow-git.ps1` (không copy lại logic
tìm/đọc folder) và thêm `Get-Dev5TicketStage` (suy trạng thái 3 stage từ danh sách file
trong 1 folder ticket). Nếu path skill scaffold trên máy bạn khác `~/.claude/skills/...`,
sửa lại dòng dot-source cho đúng máy bạn.

## Không phải việc của skill này

- Không tạo folder ticket (dùng `dev5-flow-scaffold`).
- Không ghi nội dung `requirements.md`/`investigation.md`/`testcases.md` (chờ skill
  BA/Dev/Test tương ứng).
- Không đánh giá chất lượng **nội dung** từng file `requirements.md`/`investigation.md`/
  `testcases.md` — phần đó vẫn chỉ báo cáo có/chưa có file. `-CheckQuality` đánh giá
  **chất lượng effort trên Redmine** (rework ratio, bug), không đọc/chấm nội dung 3 file
  trên — 2 việc độc lập, đừng nhầm lẫn khi user hỏi "chất lượng ticket".
