# Auto-run — quét ticket định kỳ

> **Trạng thái: thiết kế, chưa bật.** Chưa có scheduled task nào được đăng ký và chưa có script quét.
> Đọc file này khi BA yêu cầu bật auto-run, hoặc khi một lượt quét định kỳ đang chạy.

Mục tiêu: requirement luôn ở trạng thái mới nhất mà BA không phải nhớ ra lệnh update thủ công sau mỗi lần khách trả lời Q&A.

---

## 1. Lịch chạy

| | |
| - | - |
| **Khung giờ** | **9:00** và **15:00** — **giờ Việt Nam (UTC+7)** |
| **Vì sao 2 lần** | 9:00 bắt câu trả lời khách gửi đêm/sáng sớm; 15:00 bắt phản hồi trong ngày trước khi hết giờ làm |
| **Timezone** | Cố định `Asia/Ho_Chi_Minh`. Máy BA đang để giờ Nhật (UTC+9) → **không** dùng giờ máy, luôn khai báo timezone tường minh khi đăng ký lịch |

Đăng ký bằng scheduled task của Claude Code (`schedule` skill hoặc `CronCreate`), cron `0 9,15 * * *` với timezone `Asia/Ho_Chi_Minh`. Lịch chạy phía cloud nên không phụ thuộc timezone của desktop.

---

## 2. Điều kiện chạy — mặc định là KHÔNG làm gì

Nguyên tắc số một: **không có thay đổi thì không đụng vào requirement.** Requirement bị viết lại mỗi lượt quét còn tệ hơn là quên update.

Với mỗi thư mục `docs/tickets/{id}/` có `requirements.md`, kiểm tra 3 nguồn trigger:

| # | Trigger | Nguồn kiểm tra | Hành động |
| - | ------- | -------------- | --------- |
| 1 | Q&A có câu trả lời mới | Sheet `2b`: hàng chuyển sang Resolved/Done/Rejected, hoặc nội dung cột trả lời đổi so với lần quét trước | → Mode B |
| 2 | Ticket sang **Released** | Redmine MCP `get_issue` status | → **báo BA**, chờ lệnh Case B (không tự ghi spec) |
| 3 | BA ra lệnh trực tiếp | Có lệnh trong phiên (vd. phía Nhật đổi spec trong một thread trao đổi) | → theo đúng lệnh |

**Không trigger nào khớp → SKIP ticket đó, không ghi gì cả.** Kể cả không ghi lại timestamp vào `requirements.md`.

### So sánh với lần quét trước

Lưu dấu vết ở `docs/tickets/{id}/.skill-state.json`:

```json
{
  "last_scan": "2026-08-07T09:00+07:00",
  "qa_fingerprint": "<hash các ô trả lời tab 2b>",
  "redmine_status": "In Progress",
  "requirements_md_hash": "<hash requirements.md lúc SKILL ghi lần cuối>",
  "sheet_req_hash": "<hash vùng REQ trên 1.REQ lúc SKILL sync lần cuối>",
  "ba_ack": null,
  "update_columns": ["Update 2026/08/07"]
}
```

- `qa_fingerprint` đổi → trigger 1.
- `redmine_status` sang Released → trigger 2.
- `requirements_md_hash` / `sheet_req_hash` lệch → **BA đã sửa tay** → §4.

Điểm mấu chốt: hash lưu ở đây là **thứ SKILL đã ghi ra**, không phải trạng thái hiện tại. Không có mốc này thì không phân biệt được "BA sửa" với "chính skill vừa ghi".

---

## 3. Việc được phép làm khi có trigger

| Trigger | Được làm | Không được làm |
| ------- | -------- | -------------- |
| Q&A mới | Sửa đúng bullet Update tương ứng câu Q đó; thêm cột `Update yyyy/mm/dd`; sync `1.REQ` | Viết lại toàn bộ REQ; đụng mục「Hiện tại」; đụng REQ không liên quan câu Q |
| Q&A hé lộ màn hình mới | Chạy lại Phase B/C **chỉ cho phần mở rộng**; thêm Q bổ sung vào `2b` + `qa-proposed.md` | Gen lại toàn bộ bộ Q&A cũ |
| Released | Báo BA "ticket #{id} đã Released, có update spec không?" | Tự sửa `docs/specs/` |

Sau mỗi lượt có thay đổi: ghi tóm tắt vào chat/notification cho BA — *ticket nào, đổi gì, vì Q nào*.

---

## 4. BA sửa tay — phát hiện và xin xác nhận

BA thường sửa thẳng `requirements.md` hoặc Sheet cho nhanh. Auto-run **không được** đè lại những sửa đó về giá trị cũ.

### Luồng xử lý

```text
① Tính hash hiện tại của requirements.md và vùng REQ trên 1.REQ
② So với requirements_md_hash / sheet_req_hash trong .skill-state.json

   KHỚP        → skill là người ghi cuối cùng → update bình thường
   LỆCH        → có người khác sửa → sang ③

   Lưu ý: guard này CHỈ áp ở Mode B / auto-run (`--update-col`).
   Mode A là lần BA chủ động yêu cầu gen lại → bản mới chính là mốc mới,
   skill không tự hỏi lại chính mình vừa ghi.

③ So hash lệch đó với ba_ack.hash
   TRÙNG       → BA đã xác nhận rồi → im lặng, KHÔNG hỏi lại, không update
   KHÁC        → sang ④

④ STOP ticket đó. Hỏi BA đúng MỘT lần:
     "Ticket #{id}: phát hiện REQ-03, REQ-05 bị sửa so với bản skill gen ngày dd/mm.
      (1) BA cố ý sửa — giữ nguyên, đừng update
      (2) Áp update theo Q&A mới lên
      (3) Xem diff trước"

⑤ BA chọn (1) → ghi ba_ack = { hash: <hash hiện tại>, at: <ngày>, note: <lý do> }
              → lấy hash đó làm mốc mới ⇒ các lượt sau KHÔNG hỏi lại
   BA chọn (2) → update, ghi lại hash mới, xoá ba_ack
```

Bước ⑤ là phần quan trọng nhất. Thiếu nó thì 9:00 hỏi, 15:00 hỏi lại, hôm sau hỏi tiếp — BA sẽ tắt auto-run.

### Không tự trộn

Khi phát hiện lệch, **không** cố merge sửa tay của BA với update của skill. Chỉ dừng và hỏi. Auto-merge sai một lần là mất niềm tin, và không có git để rollback.

### Rủi ro khác

| Rủi ro | Cách chặn |
| ------ | --------- |
| Câu trả lời khách mơ hồ | Answer không rõ → không update, đưa vào danh sách "cần BA đọc" |
| Sửa nhầm REQ khác | Chỉ sửa bullet map 1-1 với câu Q; thay đổi khác phải do BA ra lệnh |
| Chạy hỏng hàng loạt | Lượt quét đầu sau khi bật: **dry-run** — chỉ in dự định sửa, không ghi file |
| Không có version control | Repo hiện **không phải git** → không rollback được. Nên `git init` trước khi bật auto-run |

**Mặc định khi nghi ngờ: không ghi, báo BA.**

---

## 5. Liên quan

| File | Khi nào |
| ---- | ------- |
| [`investigation-qa-sync.md`](investigation-qa-sync.md) | Đọc/ghi tab `2b` |
| [`investigation-req-sync.md`](investigation-req-sync.md) | Cột `Update yyyy/mm/dd`, sync `1.REQ` |
| [`spec-generation-flow.md`](spec-generation-flow.md) | Sau khi BA duyệt update spec (Case B) |
