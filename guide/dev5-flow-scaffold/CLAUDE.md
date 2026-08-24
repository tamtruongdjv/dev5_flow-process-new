# dev5-flow-scaffold — Quick Context

**Ecosystem**: Hệ 6 — Dev Flow Process (dev5-flow-process repo) → [INDEX.md](../INDEX.md)
**Role**: Tạo/đảm bảo folder `<sprint_version_name>/<ticket_id>/` trong repo GitHub
`dr-joy/dev5-flow-process` để BA/Dev/Test lưu output pipeline.
**MCP/CLI cần auth**: `gh` CLI (đã auth — `gh auth status`), không dùng GitHub MCP
(server đó chỉ có tool đọc, không có tool ghi/tạo file)
**Config đọc đầu tiên**: `C:/Users/tam.truong/Desktop/drjoy/redmine-kit/data/sprint_versions.md`
(resolve version id/name), `redmine-kit/scripts/lib/redmine-client.ps1` (auth Redmine API)

## Phụ thuộc
- **Gọi đến**: Redmine REST API trực tiếp (không qua MCP `search_issues` — tool đó không
  filter theo version); `gh api` để tạo file trên GitHub; MCP `drjoy-group-mcp` (qua Claude,
  không qua script) để post thông báo bước tiếp theo — xem [dang-bai-group-drjoy](../dang-bai-group-drjoy/SKILL.md)
- **Được gọi bởi**: user trực tiếp (đầu sprint, `create-sprint-folders.ps1`); skill BA/Dev/Test
  downstream **include thẳng** `scripts/lib/dev5-flow-git.ps1` + `write-ticket-output.ps1` +
  `notify-next-step.ps1` ở bước cuối workflow của chính chúng — không phải "gọi sang skill này",
  chỉ là dùng chung script

## Script/lib trong skill này
| File | Vai trò |
| --- | --- |
| `scripts/create-sprint-folders.ps1` | Scaffold cả sprint — chạy bởi user (PM), cần Redmine API key |
| `scripts/ensure-ticket-folder.ps1` | Đảm bảo 1 ticket có folder, fallback tra Redmine nếu thiếu |
| `scripts/write-ticket-output.ps1` | Ghi 1 file output vào folder có sẵn — skill BA/Dev/Test dùng, **không cần Redmine** |
| `scripts/notify-next-step.ps1` | Build contents + rule lọc POST TO (BE/TE) + từ khóa tìm bài cũ trong group Dev5 — **không tự gọi MCP**, Claude tìm bài cũ (comment nếu có, post mới nếu chưa) qua `drjoy-group-mcp` sau khi user confirm nội dung trong chat |
| `scripts/lib/dev5-flow-git.ps1` | Hàm dùng chung: tìm folder, đọc sha, ghi file qua `gh api` (xử lý sha để tránh conflict) |

## Quan trọng
- Tên folder sprint = **tên version Redmine** (vd `260821`), không dùng version id.
- Tên folder ticket = **đúng số ticket**, không kèm tên — để tìm bằng cách quét tree,
  không cần biết trước ticket thuộc sprint nào.
- Bỏ qua tracker **Bug** khi scaffold cả sprint — Bug không dùng schema `.md` này.
- Ticket chưa gán sprint / version không khớp snapshot → dừng, không đoán.
- Repo hiện đang trống, chưa có skill BA/Dev/Test nào ghi output thật — skill này là
  bước hạ tầng đầu tiên trước khi các skill đó được xây.
