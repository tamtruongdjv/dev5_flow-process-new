# Worked example (ẩn danh)

Ví dụ minh họa end-to-end: **Viewpoint → Test Case**.  
Dữ liệu **giả** — không phải ticket/PII/khách hàng thật. Module mẫu: `AT00XX` · Setting: bật/tắt bắt buộc nhập comment khi lưu.

**Phạm vi in-scope:** màn Setting · checkbox "Bắt buộc nhập comment" · export/import CSV cột cấu hình.  
**Out of scope:** màn request OT (không viết TC).

> **Tỉ lệ Priority:** H:M:L ≈ **1:2:4** → mẫu này **H=2 · M=4 · L=8** (tổng **14** TC). Scale lớn hơn cùng tỉ lệ (vd 4:7:14) cũng đúng khi màn lớn hơn.

---

## 1. Viewpoint mẫu

| Input | Output | Priority |
|-------|--------|----------|
| Bật checkbox "Bắt buộc nhập comment" rồi Save | Checkbox ON; lần lưu sau bắt buộc có comment; toast/save thành công theo spec | H |
| Lưu bản ghi khi checkbox ON — có comment hợp lệ | Lưu thành công; comment được lưu | H |
| Tắt checkbox rồi Save | Checkbox OFF; lần lưu sau cho phép bỏ trống comment | M |
| Lưu bản ghi khi checkbox ON — thiếu comment | Error message bắt buộc comment (đúng text spec); không lưu | M |
| Export CSV cấu hình (cột B = flag comment) | File CSV tải về; cột B = `あり` khi ON / `なし` khi OFF | M |
| Import CSV cột B = `あり` / `なし` | Checkbox khớp giá trị import | M |
| Import CSV cột B giá trị không hợp lệ | Không áp dụng flag sai; error message theo spec | L |
| Header export / permission / UI phụ / biên | Hành vi phụ không chặn luồng chính | L |

```
Mode: viewpoint
Sẵn sàng viết TC: Có
Viewpoint coverage: 8 dòng / Setting comment-required
TC ước tính: 14 case (H:M:L = 2:4:8 = 1:2:4)
```

---

## 2. Test Case mẫu (map từ Viewpoint)

### Metadata đầu file (map Sheet C1–C4)

| Field | Value |
|-------|-------|
| Module (C1) | Attendance |
| Screen (C2) | AT00XX, AT00YY |
| Creator (C3) | `{{creator_display}}` *(People chip trên Sheet)* |
| Screen (C4) | AP00ZZ |

**Precondition chung:** Đăng nhập user có quyền Setting · mở màn Setting module `AT00XX` · checkbox đang OFF trừ khi TC ghi khác.

### H (2 case) — chạy Jackfruit + Dev + Stg

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |
|-----|----------|--------------|-----------------|---------------|------------|-----------------|----------|
| 1 | Setting | Comment required | Bật checkbox và Save | Precondition chung | 1. Bật checkbox "Bắt buộc nhập comment" 2. Nhấn Save | 1. Checkbox giữ ON 2. Save thành công (toast/message theo spec) | H |
| 2 | Setting | Comment required | Lưu bản ghi khi checkbox ON — có comment | Checkbox ON đã Save | 1. Mở màn nhập liệu liên quan 2. Nhập comment hợp lệ 3. Save | Lưu thành công; comment được lưu | H |

### M (4 case) — chạy Jackfruit + Dev; Skip Stg

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |
|-----|----------|--------------|-----------------|---------------|------------|-----------------|----------|
| 3 | Setting | Comment required | Tắt checkbox và Save | Checkbox đang ON | 1. Tắt checkbox 2. Nhấn Save | 1. Checkbox OFF 2. Save thành công | M |
| 4 | Setting | Comment required | Lưu khi checkbox ON — thiếu comment | Checkbox ON đã Save | 1. Mở màn nhập liệu 2. Để trống comment 3. Save | Error message bắt buộc comment (đúng text spec); không lưu | M |
| 5 | Setting | CSV export | Export CSV — cột B = ON | Checkbox ON đã Save | 1. Export CSV 2. Mở file | Cột B = `あり` (hoặc giá trị ON theo spec) | M |
| 6 | Setting | CSV import | Import cột B = `あり` | Có file CSV hợp lệ | 1. Import file 2. Mở lại Setting | Checkbox = ON | M |

### L (8 case) — chỉ Jackfruit; Skip Dev & Stg

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |
|-----|----------|--------------|-----------------|---------------|------------|-----------------|----------|
| 7 | Setting | CSV export | Export CSV — cột B = OFF | Checkbox OFF đã Save | 1. Export CSV 2. Mở file | Cột B = `なし` | L |
| 8 | Setting | CSV import | Import cột B = `なし` | Có file CSV hợp lệ | 1. Import file 2. Mở lại Setting | Checkbox = OFF | L |
| 9 | Setting | CSV import | Import cột B giá trị invalid | File CSV cột B = `abc` | 1. Import file | Error theo spec; không ghi đè sai | L |
| 10 | Setting | Permission | User không quyền Setting | Account role thường | 1. Mở URL/màn Setting | Không sửa được checkbox / bị chặn theo spec | L |
| 11 | Setting | CSV export | Header CSV khớp trạng thái checkbox | Checkbox ON đã Save | 1. Export 2. Kiểm tra header | Header/cột flag khớp ON theo spec | L |
| 12 | Setting | Comment required | Lưu khi checkbox OFF — bỏ trống comment | Checkbox OFF đã Save | 1. Mở màn nhập liệu 2. Để trống comment 3. Save | Lưu thành công (không bắt buộc comment) | L |
| 13 | Setting | CSV import | Import file CSV rỗng / thiếu cột B | File thiếu cột cấu hình | 1. Import file | Error hoặc giữ cấu hình cũ theo spec; không crash | L |
| 14 | Setting | Comment required | Nhập comment rất dài (>5000 ký tự) khi ON | Checkbox ON đã Save | 1. Dán chuỗi >5000 ký tự 2. Save | Không crash; cắt/reject + message nếu spec có | L |

**Đếm Priority (mẫu 14 TC):** **H=2 · M=4 · L=8** → **H:M:L = 1:2:4** (khớp [format-config.md](format-config.md) §1).

---

## 3. Coverage tóm tắt (RTM nhẹ)

| Viewpoint / REQ (tóm tắt) | No. TC |
|---------------------------|--------|
| Bật checkbox + Save (lõi) | 1 |
| Enforce comment khi ON (happy) | 2 |
| Tắt checkbox + Save | 3 |
| Enforce comment khi ON (thiếu) | 4 |
| Export / Import ON | 5, 6 |
| Export OFF / Import `なし` | 7, 8 |
| Import invalid / file xấu | 9, 13 |
| Permission / header / OFF bỏ trống / chuỗi dài | 10, 11, 12, 14 |

---

## 4. Cách dùng example này

- Mode `viewpoint` / `tc`: bám cấu trúc + **đếm H/M/L ≈ 1:2:4** (mẫu: 2:4:8 trên 14 case).
- Màn lớn hơn: scale cùng tỉ lệ (vd H≈4 · M≈7–8 · L≈14–16).
- Không copy nguyên nghiệp vụ vào ticket thật — chỉ lấy **format**.
- Trước khi xuất Sheet/CSV: [self-check.md](self-check.md) + [format-config.md](format-config.md).
