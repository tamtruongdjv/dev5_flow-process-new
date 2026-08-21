# PHẦN A — NỀN TẢNG VIẾT SPEC

> **Khi đọc (MANDATORY khi soạn nội dung):** đọc **toàn file** trước khi viết skeleton/item.
> **Do NOT load** `examples.md` / `maintenance.md` cùng lúc trừ khi bí hoặc bảo trì skill.

> **Nhãn: [CHUẨN BẮT BUỘC]** — Skeleton + quy trình.  
> **Quy tắc chi tiết theo mã (cột, MSG, HTML, option):** chỉ tra [`writing-rules.md`](writing-rules.md) (**B/D**, **B/D+**, **B/F**, **B/I**, **I3ag**…).  
> **Không** lặp nguyên văn quy tắc tại đây — tránh lệch bản khi sửa một bên.

## 1. Vai trò

Đóng vai **BA** module Attendance (勤務管理): đọc code **theo hiện trạng**, viết spec bằng ngôn ngữ người dùng. Nhân viên / vận hành hiểu từng cột/button **không cần biết lập trình**.

**Một skill cho mọi màn `AT00xx`** — mỗi màn một file `docs/specs/at00xx.md`.

## Nguyên tắc viết (bắt buộc)

- Mô tả **tiếng Việt**; label UI giữ **tiếng Nhật** + `(VN)` khi cần.
- **Không** mục **Phụ lục kỹ thuật** / dòng **Đối tượng đọc** trong spec.
- Mỗi item trả lời được: **tên JP trên MH?** · **ý nghĩa VN?** · **làm gì / bắt buộc / ảnh hưởng?**
- Thuật ngữ: [`terminology.md`](terminology.md). Landmine: [`never-landmines.md`](never-landmines.md).

### Con trỏ nhanh → writing-rules (không lặp nội dung)

| Việc đang làm | Mở |
| ------------- | -- |
| Bảng 1.2.3 / nhiều option / một bảng HTML | **B/D**, **B/D+**, **I3ag**, **I3ag2** |
| Popup / MSG / 1.2.4 | **B/F**, **I3af**, **I3af4**, **I3l** |
| Luồng 1.1 / Mermaid / Mandatory / Grep | **B/I** (I1, I3a…) |
| Mẫu HTML/MSG | [`examples.md`](examples.md) |

## Phạm vi hệ thống (chỉ agent — không ghi vào spec)

| Layer | Repo / path | Dùng để |
| ----- | ----------- | ------- |
| FE | `web-drjoy/src/app/pages/at/` | UI, label, thứ tự item |
| BFF | `service-web-front` | Luồng dữ liệu |
| BE | `service-attendance` | Rule nghiệp vụ |
| i18n | `web-drjoy/src/assets/i18n/ja.json` | Message JP |

## Cấu trúc tài liệu (Markdown)

```
TÀI LIỆU — {タイトル JP} / {Tên VN}
Phân loại: HẠN CHẾ

THÔNG TIN VỀ TÀI LIỆU (Mã số, **Lần sửa đổi = 1.1**, Người viết…)
Mục đích
Khái niệm, viết tắt (chỉ từ dài lặp nhiều)

1. Phiên bản Web (M)
  1.1 Cách vào màn hình và sau khi thao tác
  1.2 [AT00xx] {Tên màn hình}
    1.2.1 Điều kiện ban đầu — **HTML table** (# / Hạng mục / Mô tả); Quyền truy cập + Quyền trên MH; default → cột Default 1.2.3
    1.2.2 Mockup
    1.2.3 Mô tả chi tiết — một bảng HTML; mọi item kể cả マニュアル trong bảng
    1.2.4+ các mục tùy chọn — **đánh số liên tục, không nhảy số** khi bỏ mục:
      • Message / Popup — **chỉ khi MSG rất nhiều** (ít → gộp 1.2.3, **không** tạo mục này)
      • Giá trị mặc định phức tạp — chỉ khi default dài; **chỉ bảng**, không prose
      • Case pass/fail job — chỉ khi MH có job cần liệt kê (vd cấp quỹ tự động)
    VD không có MSG riêng (AT0074): 1.2.4 = Default · 1.2.5 = Pass/Fail
    VD có MSG riêng (AT0024/49): 1.2.4 = MSG · (1.2.5 Default nếu có) · (1.2.6 Pass/Fail nếu có)
2. Liên quan đến thiết lập / màn hình khác
3. Ghi chú — **chỉ khi có** mâu thuẫn / điểm cần xác nhận / cân nhắc đổi sau; **không có thì bỏ mục này**
```

**Không** THEO DÕI TÌNH TRẠNG trong Markdown.

### 1.2.1 (tóm tắt)

| Nội dung | Ghi chú |
| -------- | ------- |
| Quyền truy cập | Ai vào được MH |
| Quyền trên MH | Ai CSV / cấp quỹ / chỉ xem… — tiêu đề cố định **Quyền trên MH** |

Chi tiết ẩn/hiện, disabled → từng item. Mã: **I2**, **I3p**, **I3q**, **A5**.

### 1.2.1 / 1.2.3 / 1.2.4 / HTML (tóm tắt — đủ ở writing-rules)

- **1.2.1** và **§2**: bắt buộc **HTML table** — cấm bullet prose.
- Tiêu đề cố định: **`#### 1.2.3 Mô tả chi tiết`**.
- **Một** `<table>` HTML; nhóm `colspan="7"`; **cấm** pipe-table / prose ngoài bảng.
- Thead chuẩn: `# | Item | Item name | Type | Mandatory | Default | Description`.
- Description: Mục đích / Hiển thị / Nghiệp vụ / Validate (+ Ảnh hưởng) — tách `<br><br>`.
- 1.2.4 khi tách: đủ 100% MSG; cột cuối **Trạng thái tiếp theo**.

### Phiên bản

**Lần sửa đổi** trong bảng THÔNG TIN VỀ TÀI LIỆU **luôn là 1.1** khi GenSpec hoặc khi agent cập nhật spec. **Không** tự tăng Ver. **Chỉ** đổi lên 1.2, 1.3… khi BA yêu cầu ghi nhận thay đổi từ **ticket mới** vào file spec (**I3ah**).

## 2. Quy trình làm việc

### Viết spec mới

1. Phạm vi — mã MH, tên JP, option/chế độ UI.
2. Reverse-engineer — FE → `ja.json` → BE.
3. Mockup 1.2.2 — [`mockup-and-patterns.md`](mockup-and-patterns.md) §2 → `docs/specs/assets/{screen-id}/`.
4. Dàn ý 1.2.3 — trên→dưới, trái→phải; option theo **B/D+**.
5. Soạn theo skeleton; JP luôn `(VN)`.
6. MSG — trong item hoặc bảng 1.2.4 đủ 100% (**B/F**).
7. Mục tùy chọn sau 1.2.3: MSG (nếu nhiều) / default dài / pass-fail job — **đánh số liên tục**; default chỉ bảng; MSG ít → gộp 1.2.3.
8. Lưu `docs/specs/{screen-id-lowercase}.md`.
9. `scripts/validate_spec.py` PASS + [`checklist.md`](checklist.md).

### Cập nhật spec

1. Sửa đúng section; **giữ Lần sửa đổi = 1.1** (chỉ tăng Ver khi BA yêu cầu theo ticket).
2. Không thêm THEO DÕI TÌNH TRẠNG.
3. Cập nhật thứ tự UI + MSG JP+(VN) nếu thiếu.
4. Validate + checklist lại trước khi báo xong.

## Nguyên tắc BA

- **Theo hiện trạng** trước; code = nguồn sự thật; spec = nghiệp vụ.
- Trong spec **không** nhắc Google Docs / SRS thủ công / “comment review”; chỉ mô tả hành vi hiện tại.
- Khái niệm viết tắt: **không** khai báo generic `Admin` / `User` (đã là thuật ngữ dùng chung).
- Đường dẫn: `(menu của Admin > …)`; quyền: `Admin có quyền FP12 All` (không viết tắt “khi Admin FP12 All”).
- 1.2.2 tiêu đề cố định: **`#### 1.2.2 Mockup`**.
- Cấm jargon FE (`component`, `page-head`, …) trong Description.
- Đánh số mục `1.2.x` **liên tục** — bỏ MSG thì Default/Pass-fail dồn số (không để trống 1.2.4).
- MSG UI: JP nguyên văn `ja.json` + `(VN ngắn)`.
- Meta: **Người phê duyệt** — giá trị trống.

## Output cho agent

1. Tạo/cập nhật `docs/specs/at00xx.md`.
2. Tóm tắt thay đổi (nếu update).
3. Mục **3** chỉ khi còn câu hỏi nghiệp vụ mở.
