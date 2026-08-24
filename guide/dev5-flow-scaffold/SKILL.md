---
name: dev5-flow-scaffold
description: >-
  Tạo folder ticket trong repo GitHub dev5-flow-process (dr-joy/dev5-flow-process)
  theo cấu trúc <sprint_version_name>/<ticket_id>/ để nhân sự BA/Dev/Test lưu output
  từng bước (requirements.md, investigation.md, testcases.md...). Dùng khi user nói
  tạo folder sprint mới, scaffold ticket, chuẩn bị folder cho sprint, hoặc khi 1 skill
  downstream cần lưu output nhưng chưa có folder cho ticket đó.
---

# Dev5 Flow Scaffold

**Một việc:** đảm bảo mỗi ticket trong pipeline BA→Dev→Test có đúng 1 folder trong repo
`dr-joy/dev5-flow-process`, tạo tự động nếu chưa có.

## Repo & cấu trúc

```
dev5-flow-process/
  <version_name>/          ← tên sprint = tên version Redmine (vd 260821), KHÔNG dùng id
    <ticket_id>/           ← tên folder = đúng số ticket Redmine
      .gitkeep             ← placeholder khi mới scaffold, chưa có output
      requirements.md      ← BA ghi vào (xem requirements-output-spec.md của skill BA)
      investigation.md     ← Dev ghi vào
      testcases.md         ← Test ghi vào
```

Ticket kéo dài qua nhiều sprint: giữ nguyên ở folder sprint bắt đầu, không tạo folder
trùng ở sprint sau.

## 2 cách dùng

### 1. Scaffold cả sprint (đầu sprint, có danh sách ticket)

`scripts/create-sprint-folders.ps1 -VersionIdOrName <id-hoặc-name>`

- Resolve version qua `data/sprint_versions.md` (redmine-kit).
- Query Redmine `issues.json?fixed_version_id=...` (không dùng MCP `search_issues` vì
  tool đó không expose filter version — gọi thẳng qua `redmine-client.ps1`).
- Bỏ qua ticket tracker **Bug** (không dùng schema `.md` này — xem `requirements-output-spec.md §1`).
- Tạo `.gitkeep` cho ticket chưa có folder, qua `gh api ... -X PUT` (đã auth qua `gh auth status`).
- Luôn chạy thử `-DryRun` trước khi tạo thật nếu là lần đầu chạy cho 1 sprint.

### 2. Đảm bảo 1 ticket đơn lẻ có folder (khi 1 skill downstream sắp ghi output)

`scripts/ensure-ticket-folder.ps1 -TicketId <id> -AutoCreate`

- Tìm folder đã có ở bất kỳ sprint nào trong repo (không cần biết trước sprint).
- Không thấy → tra `fixed_version` của ticket trên Redmine → in ra sprint dự kiến để
  confirm → tạo nếu truyền `-AutoCreate` (mặc định chỉ in ra, không tự tạo).
- Ticket chưa gán sprint trên Redmine, hoặc version id không khớp `sprint_versions.md`
  (snapshot cũ) → dừng lại, báo cần confirm thủ công, **không đoán**.

### 3. Ghi output vào folder đã có (dùng bởi skill BA/Dev/Test khác — include thẳng, không "gọi sang skill")

`scripts/write-ticket-output.ps1 -TicketId <id> -FileName requirements.md -ContentPath <file local>`

- Tìm folder ticket bằng `Find-Dev5TicketFolder` (dùng chung `scripts/lib/dev5-flow-git.ps1`).
- Không thấy folder → dừng, báo chạy `ensure-ticket-folder.ps1` trước — không tự đoán sprint.
- File đã tồn tại → tự đọc `sha` hiện tại trước khi PUT (GitHub API bắt buộc `sha` khi update,
  tránh ghi đè mất nội dung người khác vừa sửa).
- **Đây là bước cuối trong workflow của chính skill BA/Dev/Test** — viết thẳng vào `SKILL.md`
  của skill đó dưới dạng 1 bước gọi script, **không** thiết kế thành việc "phải nhớ gọi sang
  skill dev5-flow-scaffold". Giống hệt cách mọi skill Redmine include thẳng `redmine-client.ps1`
  mà không ai phải nhớ "gọi skill redmine-mcp".

### 4. Thông báo bước tiếp theo lên group Dr.JOY (sau khi bước 3 push thành công)

`scripts/notify-next-step.ps1 -TicketId <id> -CompletedRole BA|Dev|Test -FileName <requirements.md|investigation.md|testcases.md> [-RedmineUrl ...] [-GithubFileUrl ...]`

Script chỉ build sẵn dữ liệu (nội dung + rule lọc người nhận + từ khóa tìm bài cũ) —
**không tự gọi MCP, không tự post**. Toàn bộ phần MCP (`drjoy-group-mcp`, group id
`-NmEOl2kmwNSu2LXDHif` = 【チーム】Dev5) do Claude thực hiện trong chat theo đúng thứ tự:

1. `get-group-members(group_id: Dev5)` → lọc member có `fullName` chứa substring theo role
   vừa xong: `BA` xong → chứa `BE` **và** `TE` (TO cả Dev + Tester cùng lúc), `Dev` xong →
   chứa `TE` (TO Tester), `Test` xong → chứa `BE` (TO Dev). Ví dụ thực tế trong group Dev5:
   `BE` khớp *Dao BE, Hai BE, Huyen BE*; `TE` khớp *Hue Tester, Minh Tester, Chi Tester*.
2. Tìm bài đã có về ticket này trước khi quyết post mới hay comment: `search-content`
   (keyword `"[Ticket #<id>]"`, `groupId` = Dev5) hoặc quét `get-group-articles`.
   - **Đã có bài** → `create-group-comment(article_id, contents, contents_formatted, to_user_office_user_ids)`.
   - **Chưa có** → `create-group-article(group_id, contents, contents_formatted, to_user_office_user_ids)`.
3. Tool `create-group-article`/`create-group-comment` hiện KHÔNG có tham số `dryRun` —
   preview = Claude show `contents`/`contentsFormatted`/POST TO cho user ngay trong chat và
   **chờ OK** trước khi gọi tool ở bước 2 (đúng hard rule "cấm post khi chưa duyệt" của skill
   [dang-bai-group-drjoy](../dang-bai-group-drjoy/SKILL.md), chỉ khác cơ chế preview so với
   mô tả `dryRun` trong `reference.md` của skill đó).

## Shared lib

`scripts/lib/dev5-flow-git.ps1` — `Find-Dev5TicketFolder`, `Get-Dev5GhFileSha`, `Write-Dev5GhFile`.
Dot-source file này trong bất kỳ script nào cần đọc/ghi repo `dev5-flow-process` qua `gh api`,
kể cả script thuộc skill BA/Dev/Test tương lai (không cần copy lại logic).

## Không phải việc của skill này

Viết **nội dung** `requirements.md`/`investigation.md`/`testcases.md` — các skill BA/Dev/Test
tương ứng (chưa xây) sẽ làm phần nội dung, skill này chỉ cho mượn hạ tầng ghi file (script +
lib ở trên) và đảm bảo **có folder đúng chỗ** trước khi ghi.
