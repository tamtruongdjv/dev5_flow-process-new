# dev5-flow-report — Quick Context

**Ecosystem**: Hệ 6 — Dev Flow Process (dev5-flow-process repo) → [INDEX.md](../INDEX.md)
**Role**: Đọc trạng thái pipeline BA→Dev→Test của ticket trong repo GitHub
`dr-joy/dev5-flow-process`, tổng hợp báo cáo Markdown (theo sprint hoặc theo 1 ticket).
**MCP/CLI cần auth**: `gh` CLI (đã auth qua `gh auth status`) để đọc file/folder — có thể
dùng GitHub MCP thay thế vì đây chỉ là đọc (không như scaffold cần ghi), nhưng script hiện
tại dùng `gh api` cho đồng bộ với `dev5-flow-scaffold`.
**Config đọc đầu tiên (khi cần Redmine)**:
`C:/Users/tam.truong/Desktop/drjoy/redmine-kit/scripts/lib/redmine-client.ps1`

## Phụ thuộc

- **Gọi đến**: GitHub contents API qua `gh api` (đọc thôi, không ghi); Redmine REST API
  trực tiếp (`/issues/<id>.json`) khi không truyền `-NoRedmine`.
- **Phụ thuộc lib của**: `dev5-flow-scaffold/scripts/lib/dev5-flow-git.ps1`
  (`Find-Dev5TicketFolder`, `Get-Dev5GhFolderChildren`) — dot-source thẳng, không copy lại
  logic. Nếu sửa lib bên `dev5-flow-scaffold`, kiểm tra skill này còn chạy đúng không.
  Từ 2026-08-27, `-CheckQuality` còn dot-source thêm
  `redmine-kit/scripts/lib/get-time-entries.ps1` (chỉ dùng `Get-RedmineTimeEntriesForIssue`
  cấp thấp — **không** dùng `Get-RedmineTimeEntriesForIssueTree` của lib đó vì hàm này chỉ
  lấy 1 cấp con, không đủ cho cây subtask nhiều cấp của dev5-flow).
- **Không ai gọi đến skill này** (chưa có skill downstream) — là điểm cuối đọc/báo cáo của
  Hệ 6, khác `dev5-flow-scaffold` (hạ tầng ghi, được BA/Dev/Test tương lai include).

## Script/lib trong skill này

| File | Vai trò |
| --- | --- |
| `scripts/report-sprint.ps1` | Báo cáo toàn bộ ticket có folder trong 1 sprint + block bug env tổng team + (`-CheckQuality`) bảng rework ratio theo ticket |
| `scripts/report-ticket.ps1` | Báo cáo 1 ticket đơn lẻ, tự tìm sprint + (`-CheckQuality`) rework ratio/bug của chính ticket đó |
| `scripts/lib/dev5-flow-git-report.ps1` | Dot-source lib của scaffold + `Get-Dev5TicketStage` |
| `scripts/lib/dev5-flow-bug-summary.ps1` | `Get-Dev5SprintBugSummary` — đếm BugFruit/BugDev/BugStg log mới + đang tồn trong khoảng thời gian sprint (TỔNG cả team/sprint, không gắn theo ticket) |
| `scripts/lib/dev5-flow-quality.ps1` | `Get-Dev5TicketQuality` (+ `Get-Dev5DescendantIssues`) — rework ratio + bug list THEO 1 TICKET, duyệt đệ quy toàn bộ cây subtask (nhiều cấp) |
| `data/reports/` | Output `.md` mỗi lần chạy (ghi đè theo tên sprint/ticket — là snapshot mới nhất, không phải lịch sử) |

## Quan trọng

- "Stage đã xong" = **tồn tại file** đúng tên (`requirements.md`/`investigation.md`/
  `testcases.md`), không xét nội dung — vì lúc viết skill này, chưa có skill BA/Dev/Test
  nào ghi nội dung thật vào repo (repo chỉ toàn `.gitkeep`), nên chưa có ground-truth để
  định nghĩa "nội dung đầy đủ" là gì. Khi skill BA/Dev/Test được xây, cân nhắc bổ sung tiêu
  chí nội dung (vd tối thiểu N dòng, có heading bắt buộc) nếu presence-only không còn đủ.
- `report-sprint.ps1` lấy danh sách ticket từ **repo** (thư mục con của `<Sprint>/`), không
  từ Redmine — khác `create-sprint-folders.ps1` (nguồn = Redmine, lọc team+Prod Release).
  Nếu 2 nguồn lệch nhau (ticket có trên Redmine nhưng chưa có folder), báo cáo này sẽ không
  thấy ticket đó — đúng theo thiết kế (chỉ báo cáo ticket đã thực sự vào pipeline).
- File output ghi đè mỗi lần chạy (không giữ lịch sử theo thời gian) — nếu user cần so sánh
  theo thời gian, thêm `-OutFile` với tên có timestamp.
- Redmine version **không có `start_date`** trên instance này (field luôn `null` qua API) —
  `Get-Dev5SprintBugSummary` tự suy `start` = `due_date` version liền trước (cùng project,
  sắp theo `due_date`) + 1 ngày, giống quy ước `estimate-report` đã dùng. Version đầu tiên
  của project (không có version liền trước) sẽ không suy được → block bug báo rõ lý do và
  bỏ qua, không đoán bừa.
- Bug **không gắn theo từng ticket feature** trong Redmine — block bug là số liệu tổng cả
  team/sprint, không phải 1 cột theo dòng ticket. Nếu sau này Redmine có thêm quan hệ
  bug↔ticket (custom field hoặc relation), có thể nâng cấp thành cột riêng.

- Cảnh báo bug quá hạn: điều kiện là **AND** — phải vừa quá `StaleBusinessDays` ngày làm việc
  VỪA chưa đạt status `Closed`-equivalent (`is_closed`) VÀ chưa `Resolved`. Ngày làm việc đếm
  từ `created_on` (không tính chính ngày đó) đến hiện tại (`Get-Date`), bỏ qua Thứ 7/Chủ nhật
  — không trừ thêm ngày lễ (Redmine không có lịch ngày lễ để tra).

- **Rework Ratio (`-CheckQuality`)** = giờ activity `Bug Fix` / **tổng giờ thật đã log** trên
  toàn bộ cây subtask (khớp `total_spent_hours` Redmine của ticket gốc) — cố ý KHÔNG dùng
  cách 1 số sheet RCA baseline đang tính (tổng theo các cột effort dev/test cố định sẵn có
  trong sheet, có thể thiếu hoạt động không map được vào cột nào, ví dụ activity "FRS
  Creation" từng bị bỏ sót hoàn toàn khỏi mọi cột khi đối chiếu tay ticket #265139 ngày
  2026-08-27 → rework ratio hiển thị trên sheet bị lệch cao hơn thực tế). Ngưỡng mặc định
  10% theo đúng quy ước "Rework Ratio > 10%" đang dùng trong sheet baseline của team.
- `Get-Dev5TicketQuality` duyệt đệ quy **nhiều cấp** (BFS qua `parent_id`), khác hẳn
  `Get-RedmineTimeEntriesForIssueTree` của `redmine-kit` (chỉ lấy 1 cấp con) — bắt buộc phải
  đệ quy nhiều cấp vì cấu trúc ticket dev5-flow thường sâu 3-5 cấp (CodingPhase → BE →
  Coding/BugFix → …).

## Lịch sử

- 2026-08-18: tạo mới, dùng `dev5-flow-scaffold` lib đọc folder (`Get-Dev5GhFolderChildren`
  được thêm vào lib chung của scaffold để skill này dùng, không duplicate logic `gh api`).
- 2026-08-18: thêm block bug môi trường test (BugFruit/BugDev/BugStg) vào `report-sprint.ps1`
  — tổng theo team/sprint, đã test thật trên sprint 260717 (DEV05): BugFruit 1 log mới/0 tồn,
  BugDev 1 log mới/0 tồn, BugStg 0.
- 2026-08-18: thêm cảnh báo bug quá `StaleBusinessDays` (mặc định 2) ngày làm việc mà chưa
  Closed/Resolved (`Get-Dev5BusinessDaysElapsed` trong `dev5-flow-bug-summary.ps1`) — đã unit
  test hàm đếm ngày làm việc với 4 mốc ngày biết trước (kết quả đúng cả 4); chưa test được
  nhánh cảnh báo trên dữ liệu Redmine thật vì tại thời điểm viết, team DEV05 không có bug nào
  đang mở trong cửa sổ 2 sprint gần nhất (260717, 260821) — cần re-verify khi có bug tồn thật.
- 2026-08-27: thêm `-CheckQuality` (rework ratio + bug list theo ticket, đệ quy nhiều cấp)
  vào `report-ticket.ps1` và `report-sprint.ps1`, lib mới `dev5-flow-quality.ps1`. Bắt nguồn
  từ việc đối chiếu tay tổng effort ticket #268090+#265139 với sheet "RCA (8月）": phát hiện
  sheet thiếu 34.75h (rework ratio hiển thị 13.79% thay vì đúng phải ~12.15%) do 1 task
  `[BA・ITCom]` (#267566) nằm ngoài 2 nhánh CodingPhase/Test mà công thức sheet duyệt qua, và
  activity "FRS Creation" không map vào cột nào. **Chưa test bằng script mới** trên chính
  #265139 để verify khớp con số đã tính tay (35.5h rework / 292.25h tổng = 12.15%) — nên chạy
  thử `report-ticket.ps1 -TicketId 265139 -CheckQuality` và đối chiếu trước khi tin tưởng
  hoàn toàn kết quả script cho các ticket khác.
