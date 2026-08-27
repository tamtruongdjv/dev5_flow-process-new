# cycle-time-report — Quick Context

**Ecosystem**: Hệ 6 — Dev Flow Process (repo dev5-flow-process) → [INDEX.md](../INDEX.md)
**Role**: Tính Cycle Time (thời gian ticket bắt đầu → hoàn thành, gồm cả ticket bị tách theo tháng) theo sprint/member/loại ticket. Khác `dev5-flow-report` ở chỗ nguồn dữ liệu chính là **Redmine**, không phải file trong repo — repo `dev5-flow-process` chỉ dùng để **lưu output** báo cáo.
**MCP cần auth**: `user-drjoy-mcp` (Redmine) — đã dùng thật qua chat, chưa tự động hoá thành script (xem TODO).
**Trạng thái**: logic tính toán xong + có unit test; field/status mapping Redmine đã xác nhận qua chạy thật (260821) — xem reference.md.

## Phụ thuộc
- **Gọi đến**: hiện tại chỉ đọc file JSON local (`-TicketsJsonPath`); đã dùng thật MCP Redmine
  (`user-drjoy-mcp`, `search_issues`/`get_issue`) qua chat để lấy dữ liệu 260821 (chưa tự động
  hoá thành script — xem TODO trong reference.md). `scripts/push-report-to-github.ps1` dùng `gh`
  CLI (đã auth) để đẩy báo cáo lên `dr-joy/dev5-flow-process`.
- **Được gọi bởi**: user trực tiếp; chưa có skill nào khác gọi đến.
- Bản thân skill này cũng được **đẩy làm tài liệu** vào `guide/cycle-time-report/` trong repo
  `dr-joy/dev5-flow-process` (2026-08-27) để team tra cứu — xem cách làm ở
  [dev5-flow-scaffold](../dev5-flow-scaffold/CLAUDE.md) nếu cần lặp lại cho skill khác.

## Quan trọng
- Lib tính toán (`scripts/lib/cycle-time-calc.ps1`) và layer lấy dữ liệu
  (`scripts/cycle-time-report.ps1`) **tách biệt có chủ đích** — khi nối Redmine thật, chỉ sửa
  `Get-CycleTimeTicketsFromRedmine`, không sửa lib.
- Cycle time tính từ **lần đầu tiên** vào start-status đến **lần đầu tiên sau đó** vào
  end-status — ticket bị reopen không bị tính rework vào số này (chủ đích, xem reference.md).
- Gọi script bằng `&` trong cùng session, không lồng thêm `powershell -File` — mảng
  (`-SprintOrder`) sẽ bị vỡ khi truyền qua ranh giới process con.
