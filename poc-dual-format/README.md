# PoC — nhân đôi skill cho cả Cursor và Claude

**Mục đích:** đánh giá tính khả thi của việc phát hành cùng một bộ skill dưới 2 định dạng
(Claude plugin + Cursor rules), sinh tự động từ `guide/` để không phải sửa 2 lần.

**Trạng thái:** thử nghiệm trên nhánh `poc/dual-format`. **Không sửa gì trong `guide/`** —
`main` giữ nguyên 100%. Xoá PoC = xoá thư mục này, không ảnh hưởng gì.

Mẫu build sẵn: **4 skill** đại diện cho 4 tình huống khó khác nhau (xem §3).

---

## 1. Cấu trúc

```
poc-dual-format/
  tools/build-distributions.ps1   ← script sinh cả 2 bản từ guide/
  claude-plugin/                  ← bản Claude (sinh ra, không sửa tay)
    .claude-plugin/marketplace.json
    plugins/dev5-flow/
      .claude-plugin/plugin.json
      skills/<skill>/             ← bản sao guide/<skill>/, đã đổi đường dẫn
  cursor/                         ← bản Cursor (sinh ra, không sửa tay)
    rules/<skill>.mdc             ← rule sinh từ SKILL.md
    dev5-flow/<skill>/            ← references/ + scripts/ đi kèm
```

**Nguồn gốc duy nhất vẫn là `guide/<skill>/SKILL.md`.** Sửa skill ở đó rồi chạy lại script,
cả 2 bản tự cập nhật. Không bao giờ sửa trực tiếp trong `claude-plugin/` hay `cursor/`.

## 2. Chạy lại

```powershell
# 4 skill mẫu
& .\poc-dual-format\tools\build-distributions.ps1

# một skill cụ thể
& .\poc-dual-format\tools\build-distributions.ps1 -Skills backend-test

# toàn bộ 15 skill
& .\poc-dual-format\tools\build-distributions.ps1 -Skills *
```

Script xoá và sinh lại `claude-plugin/` + `cursor/` mỗi lần chạy — an toàn chạy nhiều lần.

## 3. Bốn skill mẫu và lý do chọn

| Skill | Kiểm chứng điều gì |
| --- | --- |
| `backend-test` | Skill có `references/` + script Python, nằm trong chuỗi gọi `@backend-test` |
| `code-impact-analysis` | Có đường dẫn hardcode `~/.claude/skills/...` — ca khó nhất |
| `dev5-flow-scaffold` | Hạ tầng: `scripts/` + `lib/`, được skill khác gọi sang |
| `viet-viewpoint-testcase` | Skill thuần markdown, nhiều `references/` |

## 4. Kết quả đánh giá

### Chạy được

| Hạng mục | Kết quả |
| --- | --- |
| Sinh `.mdc` từ `SKILL.md` | Được — tự bóc `name`/`description` từ frontmatter, kể cả block scalar `>-` |
| Link `[x](references/y.md)` → `@` reference của Cursor | Được — đổi thành `@.cursor/dev5-flow/<skill>/references/y.md` |
| Đường dẫn `~/.claude/skills/...` | Được — bản plugin đổi thành `${CLAUDE_PLUGIN_ROOT}/skills/...`, bản Cursor thành `.cursor/dev5-flow/...` |
| Chuỗi gọi chéo `@backend-test`, `@code-impact-analysis` | Giữ nguyên cú pháp — Cursor gọi rule bằng `@<tên rule>`, trùng với cách skill Claude gọi nhau |
| `globs` tự bật rule theo file đang mở | Có — cấu hình trong `$globsMap` của script (Claude không có tính năng này) |

### Cần xử lý trước khi dùng thật

| # | Vấn đề | Ghi chú |
| --- | --- | --- |
| 1 | `description` bị cắt ở 400 ký tự | Frontmatter `.mdc` phải là YAML một dòng. Vài skill có description rất dài (`cycle-time-report`, `drjoy-ticket-requirements`) nên bị cắt cụt, có thể ảnh hưởng độ chính xác khi Cursor tự chọn rule. Nên viết lại description ngắn cho các skill đó trong `guide/`. |
| 2 | `.cursor/rules` phải nằm trong repo Dev đang mở | PoC mới sinh ra file, chưa đặt vào repo code. Cần biết Dev mở multi-root workspace hay từng repo riêng. |
| 3 | Marketplace phải ở **root** repo | Để `/plugin marketplace add dr-joy/dev5-flow-process` chạy được thì `.claude-plugin/marketplace.json` phải ở root, không nằm trong `poc-dual-format/`. Khi chốt sẽ chuyển ra. Tạm thời test bằng đường dẫn local (§5). |
| 4 | Tham chiếu tới skill không có trong repo | `dev5-flow-scaffold` trỏ sang `dang-bai-group-drjoy` (skill local, không có ở đây); `drjoy-at-fe-ticket` trỏ `@component-architect`; `backend-dev-workflow` trỏ `commands/self-review.md`. Sinh ra link chết ở cả 2 bản. |
| 5 | File `.ps1` phải có BOM | PowerShell 5.1 đọc `.ps1` không BOM theo ANSI, ký tự tiếng Việt/em-dash trong comment làm hỏng parser. Script này đã lưu kèm BOM. |

### Chưa kiểm chứng được (cần người thật thử)

- Cursor có auto-attach đúng theo `description` không, và `@` reference tới `references/` có
  được nạp đủ không — chỉ biết khi Dev chạy thật trên ticket.
- Các human gate (`approve plan`, `acknowledge impact`, `verify OK`) có được tuân thủ trong
  Cursor không. Đây là rủi ro lớn nhất: chuỗi `backend-*` dựa hoàn toàn vào các cổng này.

## 5. Cách thử

**Bản Cursor** — copy vào repo code rồi mở Cursor, gõ `@backend-test` hoặc mở một file
`*Test.java` để xem rule có tự bật không:

```powershell
Copy-Item -Recurse .\poc-dual-format\cursor\rules      <repo-code>\.cursor\rules
Copy-Item -Recurse .\poc-dual-format\cursor\dev5-flow  <repo-code>\.cursor\dev5-flow
```

**Bản Claude** — thêm marketplace từ đường dẫn local, chưa cần push lên GitHub:

```
/plugin marketplace add <đường-dẫn-tuyệt-đối>/poc-dual-format/claude-plugin
/plugin install dev5-flow@dev5-flow
```

## 6. Xoá PoC

Xoá thư mục `poc-dual-format/` hoặc xoá nhánh `poc/dual-format`. `guide/` và `main` không
bị đụng tới ở bất kỳ bước nào.
