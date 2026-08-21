# Domain Facts — Attendance (chốt BA, áp dụng mọi ticket liên quan)

> Khác với `terminology.md` (bản đồ dịch thuật JP↔VN), file này lưu **sự thật nghiệp vụ đã chốt lâu dài**
> — không phải quyết định riêng của 1 ticket. Gặp field/case mới đã chốt tương tự kiểu này → thêm vào đây
> khi BA yêu cầu, đừng hỏi lại BA/JP mỗi ticket sau.

---

## Report Output Format — Attendance chỉ dùng Excel（chốt BA 2026-08-07）

| | |
| - | - |
| **Thực tế vận hành** | Mọi bệnh viện hiện dùng **Excel** cho report Attendance (Dayoff Report, Work Report, …). Không còn bệnh viện nào dùng bản PDF |
| **Vì sao code vẫn còn nhánh PDF** (`getIsExportToPDF()`, route `isWorkReportExcel == false`, …) | Giữ lại **thuần làm dự phòng điều tra nội bộ** — nếu Excel phát sinh lỗi dữ liệu, Dev dùng bản PDF để đối chiếu. **Không phải tính năng đang phục vụ user** |
| **Áp dụng khi viết REQ / Q&A** | Gặp nhánh PDF lúc điều tra code → ghi nhận là "nhánh dự phòng nội bộ", **không** đưa vào Description, **không** hỏi khách "có áp dụng cho PDF không" — trừ khi ticket **chủ động** nhắc PDF |
| **Không suy luận ngược** | Code còn giữ path xử lý PDF **không có nghĩa** PDF là tính năng song song đang active. Đọc code không thay được đọc thực tế nghiệp vụ — mục này chính là fact đã chốt để khỏi phải đoán |

**Fail case liên quan:** FC-05 (`fail-cases.md`) — ticket #272614 từng hỏi khách "PDF版の休暇簿も対象にしますか" dù ticket chỉ nói Excel. Domain fact này là nguyên nhân gốc: lúc đó chỉ biết "đừng hỏi ngoài DELTA" mà không biết **tại sao** PDF vẫn còn trong code.

---

## (Thêm domain fact mới tại đây khi BA chốt)

Mỗi mục mới ghi: ngày chốt, phạm vi áp dụng (một MH hay toàn Attendance), và fact cụ thể — theo đúng format mục trên.
