# Investigation Excel — sheet mapping

Team template: **【Investigation】#XXXXX_...xlsx**

| Sheet | Vai trò | Skill output |
|-------|---------|--------------|
| **Điều tra** | Nội dung điều tra chi tiết (BE điền) | → [report-template.md](report-template.md) (file `.md`) |
| **3.DEV** §1 | Giải pháp đối ứng (platform BE/FE/Android/iOS) | Tóm tắt trong chat; BE row → "Refer sheet Điều tra" |
| **3.DEV** §2 | System Design (API, DB, JOB, Script, Lib) | Section Job/Batch/DB trong MD nếu có |
| **3.DEV** §3 | Phạm vi ảnh hưởng (API, Chức năng) | Section `## 3. Phạm vi ảnh hưởng` cuối MD |
| **4.Test Plan** | QA test plan | Ngoài scope skill (trừ khi user yêu cầu) |

## Sheet Điều tra — section order (bắt buộc)

```
1. Title (H1)
2. Bối cảnh
3. Phạm vi đã xác nhận
4. Luồng xử lý hiện tại (mermaid)
5. Logic hiện tại vs spec mới (bảng + case)
6. Giải pháp đề xuất (pseudo-code + lưu ý)
7. File cần sửa (bảng)
8. Unit tests cần thêm (bullet)
9. Không cần sửa (bullet)
10. 3. Phạm vi ảnh hưởng (từ 3.DEV §3)
```

## Sheet 3.DEV §3 — cột

| Cột | Header | MD section |
|-----|--------|------------|
| API | Type / API (endpoint) / 備考 | `### API bị ảnh hưởng` |
| Chức năng | Chức năng / Ghi chú test | `### Chức năng liên quan` |
| JOB | JobType / JobName / Logic | `### Job / Batch / Recovery` |

## File MD output

| Item | Rule |
|------|------|
| Directory | `cursor-docs/` |
| Pattern | `#257031-at0074-{slug}-impact-investigation.md` |
| Encoding | UTF-8 |
| Links | Relative path từ workspace root hoặc full path service |

## Paste vào Excel (manual)

1. Agent pass **Report quality gate** ([SKILL.md](SKILL.md)) rồi ghi file `.md` đầy đủ
2. Dev copy nội dung vào sheet **Điều tra** (cột B)
3. Dev điền tóm tắt **3.DEV** §3 từ section cuối MD
4. BE row §1 → link/path tới file MD hoặc "Refer sheet Điều tra"

Nếu ticket có bảng Hiện tại/Update: MD phải có **Spec vs Workspace** (Cần sửa? = Có / Đã khớp / Verify).

## Google Sheet online (nếu dùng)

- Tab tương đương: **3.DEV** (gid=`979344819` trên sheet team)
- Mode: append dòng mới (index), MD vẫn là source of truth
