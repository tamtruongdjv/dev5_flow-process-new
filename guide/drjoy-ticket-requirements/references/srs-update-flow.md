# Update SRS trực tiếp（chỉ lệnh BA）

> **Không** tạo file `spec-delta-at00xx.md` riêng.  
> Mode A/B **chỉ** ghi `requirements.md` + Q&A — **không** sửa `docs/specs/`.  
> Update SRS master **chỉ khi BA lệnh rõ**（vd. `Merge spec #…` / `Update spec #… vào AT00xx`）.

---

## 1. Khi nào được sửa `docs/specs/`

| Được | Không được |
| ---- | ---------- |
| BA lệnh **Merge spec** / **Update spec** + chỉ rõ ticket（± màn AT00xx） | Mode A / Mode B thường |
| SRS `docs/specs/at00xx.md` **đã tồn tại** | Màn **chưa** có SRS → **không** tạo file mới ở bước này; báo BA dùng GenSpec |
| REQ đã chốt（Q&A Done / Approved）cho phần đang sửa | Ghi đè khi chưa chắc → **confirm BA** |

---

## 2. Flow

```text
Mode A / Mode B
  → requirements.md + Q&A only
  → KHÔNG tạo spec-delta
  → KHÔNG sửa docs/specs/

BA 「Merge spec #273663」hoặc「Update spec #273663 vào AT0024」
  → Đọc requirements.md（+ Q&A Done）đã chốt
  → Mở docs/specs/at00xx.md từng màn liên quan
  → Sửa đúng item（xem §3）
  → Báo BA: list item đã thêm / xóa / thay
```

Nhiều màn → sửa **từng** `docs/specs/at00xx.md` riêng; không đụng màn ngoài phạm vi lệnh.

---

## 3. Rule sửa đúng item（bắt buộc）

Mục tiêu: **đúng chỗ, đúng item** trên MH — **không** ảnh hưởng item / section / hàng khác.

| Trường hợp | Cách làm |
| ---------- | -------- |
| **Thừa** | Xóa **chỉ** đoạn / bullet / hàng / MSG **không còn đúng** theo REQ đã chốt |
| **Thiếu** | Bổ sung vào **đúng** section / ô Description / bảng MSG của item đó（format GenSpec: HTML 7 cột, bullet `•`） |
| **Sai** | Xóa nội dung **cũ của đúng item đó** → thay bằng nội dung mới từ REQ |
| **Item khác** | **Không** đụng — không rewrite cả file, không “làm sạch” ngoài phạm vi |

### Định vị item trước khi sửa

1. Xác định **mã MH**（AT0024…）+ **option / section**（vd. Option 休暇, popup 有効期限, bảng MSG）.  
2. Tìm heading / anchor / hàng bảng tương ứng trong `docs/specs/at00xx.md`.  
3. Chỉ `StrReplace` / edit trong phạm vi item đó（giữ nguyên hàng/cột/item lân cận）.  
4. Nếu **không tìm thấy** chỗ gắn → **confirm BA**（không đoán nhét lung tung）.

### NEVER khi update SRS

- Regenerate **toàn bộ** file trừ BA lệnh GenSpec full.  
- Sửa màn **không** nằm trong lệnh / không có trong REQ chốt.  
- Đổi thuật ngữ / layout item ngoài phạm vi ticket.  
- Tạo `docs/tickets/{id}/spec-delta-*.md`（đã bỏ）.

---

## 4. Nguồn nội dung update

| Nguồn | Vai trò |
| ----- | ------- |
| `docs/tickets/{id}/requirements.md` | **Master** hành vi đã chốt |
| Q&A Done trên Investigation | Xác nhận detail |
| `docs/specs/at00xx.md` hiện tại | Chỗ gắn item |
| `terminology.md` | Thuật ngữ khi viết Description |

Format đoạn mới: giống GenSpec（bảng 7 cột, MSG JP+(VN), …）.

---

## 5. Màn chưa có SRS

| | |
| - | - |
| Ticket đổi AT0027 nhưng **không** có `docs/specs/at0027.md` | **Không** tạo file SRS ở lệnh Merge |
| Việc làm | Báo BA: GenSpec màn đó trước（skill `drjoy-attendance-ba`）theo code/REQ mới nhất |
| Ticket có cả màn có SRS + chưa có | Chỉ update màn **đã có** file; liệt kê màn thiếu trong chat |

---

## 6. Output sau khi BA lệnh

Trong chat / `docs/tickets/{id}/`（tuỳ chọn ghi ngắn vào `meta.md`）:

```markdown
## SRS updated
| File | Item | Thao tác |
| docs/specs/at0024.md | Popup 有効期限 | Thay |
| docs/specs/at0024.md | MSG B-new-1 | Thêm |
| docs/specs/at0022.md | — | Chưa có lệnh / chưa có SRS |
```

---

## 7. Quan hệ GenSpec

| Skill | Việc |
| ----- | ---- |
| `drjoy-ticket-requirements` | REQ/Q&A; **update SRS in-place** khi BA lệnh |
| `drjoy-attendance-ba` (GenSpec) | Gen **full** SRS lần đầu / khi BA lệnh GenSpec |

Mode A/B **không** tự sửa `docs/specs/`.

---

## 8. Trigger

| Lệnh BA | |
| ------- | - |
| `Merge spec #…` | Update mọi màn có SRS trong phạm vi ticket（theo REQ） |
| `Merge spec #… vào AT00xx` | Chỉ màn đó |
| `Update spec #…` | Cùng nghĩa Merge（in-place） |
