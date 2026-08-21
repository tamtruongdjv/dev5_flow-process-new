# Spec Generation & Update — Case A / Case B

Hai tình huống ticket đụng tới `docs/specs/at00xx.md`. Đọc file này khi Phase B ra màn hình chưa có spec (Case A), hoặc khi BA lệnh update spec sau Released (Case B).

| | Điều kiện | Ai viết spec |
| - | --------- | ------------ |
| **Case A** | Màn hình mới — `docs/specs/at00xx.md` **chưa tồn tại** | Bàn giao skill `drjoy-attendance-ba` |
| **Case B** | Màn hình đã có spec, ticket sang **Released** + **BA ra lệnh** | Skill này sửa in-place |

---

## Case A — màn hình mới

Xảy ra khi Phase B xác nhận một `AT00xx` nằm trong phạm vi nhưng repo chưa có file spec tương ứng.

### Phân vai

| Nội dung | Ở đâu |
| -------- | ----- |
| Mô tả **chi tiết** field, logic, MSG, mockup, màn hình liên quan | `docs/specs/at00xx.md` |
| REQ cho Dev/TE — **tóm tắt** phạm vi + link sang spec | `docs/tickets/{id}/requirements.md` |

Lý do tách: viết chi tiết ở cả hai nơi thì hai nơi sẽ lệch nhau sau vài lần sửa. Spec là nơi mô tả màn hình; REQ là nơi nói ticket này đụng vào cái gì.

### Trình tự

```text
① Phase B ra AT00xx chưa có spec
② Gọi skill drjoy-attendance-ba GenSpec cho AT00xx
   • Input: ticket description, mockup/Figma, phạm vi từ Phase B
   • Output: docs/specs/at00xx.md + docs/specs/assets/at00xx/
   • Validate: python <skill-dir>/scripts/validate_spec.py docs/specs/at00xx.md
③ Viết requirements.md — mục cho AT00xx ghi tóm tắt:
   • Hiện tại: màn hình mới, chưa có
   • Update: tóm tắt 2–5 bullet phạm vi + link [Spec AT00xx](../../specs/at00xx.md)
④ Decision audit + Q&A chạy bình thường trên phạm vi đó
```

**Làm cùng lượt với requirements** — không để spec sang ticket sau, vì REQ đang trỏ link tới nó.

### Ranh giới

- Skill này **không** tự viết nội dung spec theo format 7 cột — đó là việc của `drjoy-attendance-ba`.
- Nếu chưa đủ mockup/thông tin để GenSpec → báo BA, **không** tạo file spec rỗng rồi link vào REQ.

---

## Case B — update spec màn hình đã có

### Điều kiện đủ (cả hai)

1. Ticket sang **Released** trên Redmine.
2. **BA ra lệnh rõ**: `Merge spec #{id}` / `Update spec #{id}`.

Released **một mình không đủ**. Auto-run phát hiện Released thì báo BA, không tự ghi — xem [`auto-run.md`](auto-run.md) §3.

### Nguyên tắc sửa — đúng chỗ, giữ phần còn lại

```text
① Đọc requirements.md mục「Update」của ticket (bản đã chốt sau Mode B)
② Map từng REQ → đúng item trong docs/specs/at00xx.md
   • Nội dung mới      → thêm vào đúng item
   • Nội dung sửa      → thay đúng dòng/ô cũ
   • Nội dung bỏ       → xoá đúng dòng đó
③ Mọi phần KHÔNG nằm trong REQ → giữ nguyên tuyệt đối
④ Validate: python <skill-dir>/scripts/validate_spec.py docs/specs/at00xx.md
⑤ Báo BA diff đã áp: item nào đổi, dòng nào
```

Chi tiết thao tác in-place + quy ước 「Lần sửa đổi」: [`srs-update-flow.md`](srs-update-flow.md).

### Cấm

- **Không** viết lại cả section hay cả file vì "cho gọn".
- **Không** tạo `spec-delta-*.md` riêng — sửa thẳng vào spec.
- **Không** đụng mục「Lần sửa đổi」nếu BA không yêu cầu.
- Map không chắc chắn REQ này ứng với item nào → **hỏi BA**, không đoán rồi ghi.

### Khi spec vừa bị sửa tay

Nếu `docs/specs/at00xx.md` có thay đổi chưa rõ nguồn gốc (BA hoặc người khác vừa sửa) → dừng, báo BA để xác nhận trước khi áp REQ lên.

---

## Liên quan

| File | Khi nào |
| ---- | ------- |
| [`srs-update-flow.md`](srs-update-flow.md) | Thao tác sửa spec in-place chi tiết |
| [`code-investigation.md`](code-investigation.md) | Màn chưa có spec — dò code để xác định phạm vi |
| [`auto-run.md`](auto-run.md) | Phát hiện Released trong lượt quét định kỳ |
