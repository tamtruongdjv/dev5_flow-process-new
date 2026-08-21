# Đường dẫn / Mockup / Pattern câu

> **Khi đọc:** khi làm 1.1 đường dẫn, 1.2.2 mockup (Figma/ảnh), hoặc chỉnh câu Description.
> **Do NOT load** nếu MH không có mockup/đường dẫn cần chỉnh ở vòng này.

> **Nhãn: [BỔ SUNG THỰC THI]** — Bắt buộc khi viết đường dẫn, mockup, pattern câu Description.
> **Nếu xung đột với Phần A hoặc B → theo Phần A/B.**

Phần này chỉ giữ **pattern thao tác**. Skeleton spec và quy tắc mã nằm ở A–B; checklist ở C.

---

## 1. Đường dẫn (menu)

```text
Đường dẫn: 設定 > 帳票設定 > 休暇簿（Excel）
```

- Dấu **`>`** có khoảng trắng hai bên; label **tiếng Nhật** như trên menu (+ `(VN)` khi cần trong câu mô tả).
- Chỉ đường **tới MH đang viết** — **không** ghi back / quay MH khác / giữ điều kiện search trong dòng Đường dẫn.
- Không ghi URL `/at/at00xx`.
- Nhiều chế độ / tab: ghi rõ option đang mô tả.

Cấu trúc section đầy đủ của file spec: xem [`foundation.md`](foundation.md) — Cấu trúc tài liệu (không lặp lại ở đây).

---

## 2. Mockup (1.2.2) — nguồn ảnh & bố cục

Mục **1.2.2 Mockup** phải gắn ảnh đúng từng vùng / trạng thái màn hình.

Tiêu đề section cố định: `#### 1.2.2 Mockup` (không dùng “Hình ảnh minh họa”).

**Thứ tự ưu tiên nguồn ảnh mặc định (bắt buộc thử đủ trước khi để placeholder):**

1. **Figma** — design chính thức của MH (master file Attendance PC/Mobile — xem §2.0).
2. **Ảnh đính kèm** — SRS Google Docs export, ảnh BA gửi trong chat/ticket, hoặc file đã có trong `docs/specs/assets/`.
3. Chỉ **placeholder** khi cả hai nhóm trên không có / không truy cập được — ghi lý do ngắn mục 3.

**Ghi đè tạm thời:** Nếu PA/BA **chỉ rõ thứ tự khác** cho lần GenSpec đó (vd “ưu tiên SRS trước”, “chỉ dùng ảnh ticket #…”) → làm **đúng lệnh lần đó**, không áp dụng thứ tự mặc định.

Lưu ảnh → `docs/specs/assets/{screen-id}/` → gắn vào 1.2.2. **Không** ghi trong spec là ảnh lấy từ đâu.

### 2.0 Figma — master Attendance (mặc định, không cần gửi lại link mỗi lần)

**File master** (cấu hình sẵn trong [`config.example.md`](config.example.md)):

| Platform | fileKey | Ghi chú |
| -------- | ------- | ------- |
| PC | `rgi1b93CBrpV1Grbb8mU63` | `AT_勤怠機能_PC` |
| Mobile | `oY3pvtk0bIOOtXLf0NIqoH` | `AP_勤怠機能_Mobile` |

**Điều kiện tự động:** Figma MCP đã auth + agent có quyền file. GenSpec **không bắt buộc** PA gửi lại link master — agent lấy `fileKey` từ config. Chỉ cần link/node khi: BA chỉ định file khác, frame nằm ngoài master, hoặc cần `node-id` cụ thể cho popup/trạng thái lẻ.

**Quy trình tìm mockup theo mã MH (`AT00xx`):**

1. Chọn file PC hoặc Mobile theo platform của MH (web → PC; app → Mobile; không chắc → thử PC trước).
2. **Figma MCP** `get_metadata` trên fileKey → tìm frame/layer tên chứa `AT00xx` (vd `AT0024 申請`, `AT0001 出勤簿`).
3. Drill-down **từng node** cần mockup (màn chính → filter → popup/lỗi) — **không** bulk-export cả file.
4. `get_screenshot` (hoặc tool export tương đương) từng frame → lưu `docs/specs/assets/{screen-id}/AT00xx_….png`.
5. Gắn vào **1.2.2** đúng vị trí (màn chính → filter → bảng/option → popup).

Link có `node-id` trong SRS/ticket → dùng trực tiếp thay bước 2–3 nếu khớp MH.

Không chỉ mô tả design bằng chữ mà bỏ qua việc lưu và gắn ảnh.

### 2.1 Ảnh đính kèm — SRS export & ảnh BA (fallback sau Figma)

**A. Trích ảnh từ SRS Google Docs**

Khi Figma không đủ frame/trạng thái, hoặc MCP lỗi, và Sheet/ticket có link SRS tab Official đã nhúng screenshot:

1. **Google Drive MCP** `export_file` — `mime_type: text/html` — `file_id` = document ID SRS.
2. Lưu JSON export (hoặc truyền thẳng) → chạy `scripts/extract_srs_images.py <export.json> docs/specs/assets/{screen-id}/`.
3. Script giải mã base64 HTML, tách `<img src="data:image/...">`, đặt tên theo nhãn gần ảnh (`AT00xx_Default`, `AT00xx_01`, …).
4. Ảnh không có nhãn → đổi tên thủ công theo thứ tự mockup trong SRS; ghi chú mục 3 nếu không chắc.
5. **Không** để `| | |` / “bổ sung sau” khi nguồn đính kèm đã có ảnh tương ứng.

*(Doc SRS gộp nhiều MH — VD AT0104+AT0105: export một lần, lọc prefix `AT0104` / `AT0105` khi đặt tên.)*

**B. Ảnh BA gửi thủ công / đã có trong repo**

1. Dùng ảnh user gửi hoặc file sẵn trong `assets/{screen-id}/`.
2. Copy/đổi tên theo mã `AT00xx_…` (§2.3).
3. Gắn vào **1.2.2** đúng vùng / trạng thái ảnh thể hiện.

### 2.2 Ba trường hợp đầu vào (kết hợp nguồn)

**(1) Chỉ Figma (hoặc chỉ master file §2.0)**

→ Làm §2.0 đủ frame cần mockup.

**(2) Chỉ ảnh đính kèm**

→ Làm §2.1 A hoặc B.

**(3) Cả Figma và ảnh đính kèm**

1. **Mặc định:** Figma cho slot còn thiếu / màn chính; ảnh đính kèm bổ sung popup/lỗi/trạng thái đặc biệt không có trên Figma.
2. Với từng vị trí: chọn ảnh rõ / đúng trạng thái / khớp UI hơn.
3. Không bỏ một nguồn chỉ vì đã có nguồn kia.
4. Lưu file đã chọn và gắn **1.2.2**.

Mâu thuẫn version: ưu tiên **Figma (design chính)** trừ khi BA chỉ định ngược lại; không chắc → ghi ngắn mục **3. Ghi chú**.

### 2.3 Fallback khi Figma / ảnh đính kèm không dùng được

Nếu xảy ra một trong các tình huống sau:

- Figma MCP lỗi / chưa login / không có quyền file;
- Link không có `node-id` và không xác định được frame;
- Không xuất được screenshot Figma;
- **SRS export** lỗi / không quyền Docs / HTML không có embedded image;

→ **Không dừng spec.** Làm lần lượt:

1. Báo ngắn cho BA (hoặc ghi mục 3) lý do chưa lấy được từ nguồn đó.
2. Chuyển sang nguồn kế tiếp trong §2 (**Figma → ảnh đính kèm**), trừ khi BA đã chỉ định thứ tự khác.
3. Nếu chưa có ảnh → vẫn viết đủ 1.1 / 1.2.1 / 1.2.3 / MSG; **1.2.2** ghi chú “chờ ảnh” + lý do; **cấm** hàng `| | |` trống (I7a).

### 2.4 Đặt tên & format trong spec

- Mã: `AT00xx:` (toàn màn/tab), `AT00xx_01`, `_02a`, `_02b` (vùng/popup/lỗi).
- File: `docs/specs/assets/{screen-id}/AT00xx_01.png`.
- Mỗi khối Markdown: **2 hàng** (ảnh + mô tả mã) — cấm hàng `| | |` trống (I7a).
- Thứ tự nhóm: header/filter → bảng theo option → popup.
- Description tham chiếu: `như hình AT00xx_02b`.
- (Không bắt buộc) ghi chú ngắn dưới ảnh: MH / vùng / trạng thái là gì — **không** ghi “Nguồn: Figma…” / “Nguồn: ảnh BA gửi”.

Chi tiết mã I4–I7b: [`writing-rules.md`](writing-rules.md) I.2.

---

## 3. Pattern câu trong Description

Dùng các khung câu sau trong Description (HTML, bullet `•`):

| Pattern | Dùng khi |
| ------- | -------- |
| **Click / Hover** | Nút, danh sách chọn |
| **Khi ON / OFF** | Checkbox, radio |
| **Khi click button:** | Lưu, xóa, gửi — loading / success / lỗi |
| **Trường hợp…** | Validate |
| **Chỉ hiển thị khi…** | Điều kiện ẩn/hiện |
| **Ưu tiên / Format** | Quy tắc lấy giá trị hiển thị |

- Liệt kê ý: **`•`**; ý nhỏ: **`&nbsp;&nbsp;•`** — cấm `+` và gạch `-` liệt kê.
- Tránh: `Load from DB`, tên field/API, container DOM, “Không ghi DB”.
- Thuật ngữ BA được phép: **Disable**, **ON/OFF**, **N/A**, **setting**, **request**, **Admin**, **User** (xem B/C).
- MSG JP: nguyên văn + `(VN ngắn)`; toast / loading ghi rõ hành vi.

Map cột bảng item, đánh số item, 1.2.1 / 1.2.4 chi tiết: xem [`foundation.md`](foundation.md) và [`writing-rules.md`](writing-rules.md) (B/D, B/I) — không lặp tại đây.

---
