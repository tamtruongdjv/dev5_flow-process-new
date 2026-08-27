---
name: cycle-time-report
description: >-
  Tính Cycle Time (thời gian từ lúc ticket bắt đầu được làm đến lúc hoàn
  thành) cho sprint Redmine — trung bình/median/p85, theo sprint/theo
  member/theo loại ticket, phân bố (histogram), so sánh giữa các sprint.
  Dùng khi user hỏi cycle time, tốc độ xử lý ticket, ticket mất bao lâu để
  xong, so sánh tốc độ giữa các sprint, throughput/lead time team. Hỗ trợ cả
  ticket bị tách làm trước theo tháng (tag "N月一部実装"/"N月事前開発") — gộp
  cycle time từ ticket con sớm nhất đến ticket gốc Released. Đã chạy thật với
  MCP Redmine (field/status mapping xác nhận trong reference.md); truy vấn tự
  động vẫn đang làm tay qua chat, chưa có script fetch tự động — xem TODO.
  Cũng dùng để đẩy báo cáo cycle time lên GitHub (repo dev5-flow-process).
---

# Cycle Time Report

Tính Cycle Time cho ticket/sprint từ dữ liệu lịch sử đổi status. Tách rõ 2 lớp:

1. **Logic tính toán** (`scripts/lib/cycle-time-calc.ps1`) — thuần, không gọi Redmine/MCP, đã có
   unit test đầy đủ, dùng được ngay hôm nay.
2. **Nguồn dữ liệu** (`Get-CycleTimeTicketsFromRedmine` trong `scripts/cycle-time-report.ps1`) —
   **chưa wiring**, đang chờ user cung cấp field/mapping thật. Xem TODO chi tiết trong
   [references/reference.md](references/reference.md).

## Đọc gì khi nào

| File | Vai trò |
| --- | --- |
| [references/reference.md](references/reference.md) | **Đọc trước** — schema input, định nghĩa cycle time, business vs calendar days, field mapping Redmine đã xác nhận, TODO wiring |
| [scripts/lib/cycle-time-calc.ps1](scripts/lib/cycle-time-calc.ps1) | Tính cycle time cho **1 ticket đơn** — đọc comment trong file nếu cần hiểu vì sao chọn cách tính (vd "lấy lần đầu tiên" cho ticket bị reopen) |
| [scripts/lib/cycle-time-groups.ps1](scripts/lib/cycle-time-groups.ps1) | Tính cycle time cho **content group** — ticket gốc (Prod Release=Yes) bị tách thành nhiều ticket con tiêu đề "... một phần vào tháng X". Dot-source SAU `cycle-time-calc.ps1`. |
| [scripts/cycle-time-report.ps1](scripts/cycle-time-report.ps1) | Layer trình bày: đọc JSON → gọi lib → in bảng + ghi `data/reports/*.md` |
| [scripts/test-cycle-time-calc.ps1](scripts/test-cycle-time-calc.ps1) / [scripts/test-cycle-time-groups.ps1](scripts/test-cycle-time-groups.ps1) | Unit test — chạy để xác nhận logic vẫn đúng sau khi sửa lib |
| [scripts/push-report-to-github.ps1](scripts/push-report-to-github.ps1) | Đẩy báo cáo (`.md`/`.html` đã ghi ở `data/reports/`) lên GitHub, mặc định repo `dr-joy/dev5-flow-process` thư mục `<version>/reports/` |
| [data/sample/sample-tickets.json](data/sample/sample-tickets.json) | Fixture demo theo đúng schema |

## Đẩy báo cáo lên GitHub

Sau khi `cycle-time-report.ps1` ghi xong `.md` (và có thể xuất thêm `.html` cho Artifact), đẩy
lên GitHub bằng:

```powershell
& .\scripts\push-report-to-github.ps1 -Version 260821 `
    -LocalMarkdown .\data\reports\260821-cycle-time.md `
    -LocalHtml .\data\reports\260821-cycle-time.html
```

Mặc định đẩy vào `dr-joy/dev5-flow-process` → `<Version>/reports/` (đặt cạnh folder ticket sẵn
có của repo đó, xem [dev5-flow-scaffold](../dev5-flow-scaffold/SKILL.md) — cùng chỗ tra cứu,
không tạo repo/thư mục rời rạc riêng). Đổi `-Owner`/`-Repo`/`-RepoBasePath` nếu cần đẩy nơi
khác. Dùng `gh api` qua [scripts/lib/github-push.ps1](scripts/lib/github-push.ps1) (cùng pattern
với `dev5-flow-scaffold/scripts/lib/dev5-flow-git.ps1`) — **không** dùng GitHub MCP (server đó
chỉ có tool đọc, không ghi được) và không `git clone`. Ghi đè file đã tồn tại tự động (tự đọc
`sha` trước khi PUT), an toàn chạy lại nhiều lần cho cùng version.

## Ticket gốc bị tách thành nhiều ticket con ("... một phần vào tháng X")

Khi user hỏi cycle time cho các ticket **có Prod Release = Yes** và tiêu đề kiểu "triển khai một
phần vào tháng X": dùng [scripts/lib/cycle-time-groups.ps1](scripts/lib/cycle-time-groups.ps1)
(`Invoke-CycleTimeGroupAnalysis`) thay vì `Invoke-CycleTimeAnalysis` thường — logic và field
mapping Redmine thật (Prod Release = custom field 131, Team phụ trách = custom field 86, giá trị
Dev05 = `"DEV05：タム"`) nằm ở [references/reference.md § content group](references/reference.md).
**Luôn confirm với user trước khi chạy thật** (target version cụ thể, phạm vi loại quan hệ
related tính vào) — đây là yêu cầu tường minh của user, không tự suy diễn rồi chạy luôn.

## Workflow ngắn

1. **Chưa có dữ liệu Redmine thật** → dùng ngay với file JSON có sẵn (của user cung cấp, hoặc
   fixture demo) theo schema ở [references/reference.md](references/reference.md).
2. Chạy: `& .\scripts\cycle-time-report.ps1 -TicketsJsonPath <file> -Unit BusinessDays` (gọi trực
   tiếp bằng `&`, **không** bọc thêm `powershell -File` lồng bên ngoài — xem lý do trong
   reference.md § Cách chạy thử).
3. Script tự in bảng ra console **và** ghi `data/reports/cycle-time_*.md` — agent **luôn** dựng
   thêm 1 bản `Artifact` trực quan từ nội dung đó cho user xem, không chỉ trả text thuần trong
   chat (quy tắc chung của toàn hệ skill, xem [CLAUDE.md](../CLAUDE.md)).
4. Nếu có ticket bị bỏ qua (`skipped.no_start_status` / `skipped.not_done_yet`) → **báo rõ số
   lượng** cho user, đừng lờ đi — số liệu tổng hợp có thể thiếu ticket đang dở hoặc ticket chưa
   từng "In Progress".
5. Nhận xét thêm về tốc độ/xu hướng (vd "sprint này chậm hơn sprint trước") phải đánh dấu rõ là
   nhận xét cá nhân (`> *Nhận xét (tham khảo):* ...`), tách khỏi phần số liệu — theo tỷ lệ 70%
   số liệu / 30% đánh giá trong [CLAUDE.md](../CLAUDE.md).

## Khi user cung cấp dữ liệu Redmine thật

Đọc TODO trong [references/reference.md § TODO khi wiring Redmine thật](references/reference.md)
và implement `Get-CycleTimeTicketsFromRedmine` trong `scripts/cycle-time-report.ps1`. **Không**
sửa `scripts/lib/cycle-time-calc.ps1` cho việc này — lib nhận input generic, chỉ cần convert dữ
liệu Redmine sang đúng schema rồi truyền vào, giữ logic tính toán và lớp lấy dữ liệu tách biệt.

## Dễ nhầm với

- `estimate-report`: đo **giờ estimate** (dự kiến vs còn lại) theo member, không đo **thời gian
  thực tế** ticket mất bao lâu để xong.
- `theo-doi-tien-do-team`: theo dõi tiến độ **real-time** (deadline sắp trễ, estimate bị đổi),
  không phải chỉ số tốc độ xử lý lịch sử theo sprint.
- `dev5-flow-report` (cùng Hệ 6): đọc ticket đang ở **bước nào** trong pipeline BA→Dev→Test,
  nguồn dữ liệu là **file trong repo** `dev5-flow-process` (requirements.md/investigation.md/
  testcases.md có tồn tại không). `cycle-time-report` đo **tốc độ** (mất bao lâu), nguồn dữ
  liệu là **Redmine** — chỉ dùng chung repo đó làm nơi lưu output báo cáo, không đọc pipeline.
