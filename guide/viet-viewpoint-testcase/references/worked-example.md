# Worked example (ẩn danh)

Ví dụ minh họa end-to-end: **Viewpoint → Test Case**.  
Dữ liệu **giả** — không phải ticket/PII/khách hàng thật. Module mẫu: `AT00XX` · Setting: bật/tắt bắt buộc nhập comment khi lưu.

**Phạm vi in-scope:** màn Setting · checkbox "Bắt buộc nhập comment" · export/import CSV cột cấu hình.  
**Out of scope:** màn request OT (không viết TC).

> **Tỉ lệ Priority:** H:M:L ≈ **1:2:4** → mẫu này **H=2 · M=4 · L=8** (tổng **14** TC).
>
> **Thứ tự TC:** theo **màn** rồi mới H→M→L trong màn — [tc-order-and-legacy.md](tc-order-and-legacy.md). Mẫu 1 màn nên không thấy “nhảy màn”.
>
> **Format TC:** `[DATA]` + `[STEPS]` + `[EXPECTED]` — mỗi step/assert = **`auto  // diễn giải`** cùng dòng. Chi tiết: [tc-automation-format.md](tc-automation-format.md).

---

## 1. Viewpoint mẫu

| Input | Output | Priority |
|-------|--------|----------|
| [Default] Checkbox "Bắt buộc nhập comment" trên lý do/tháng chưa từng Save | Checkbox = **OFF** (default lúc release) | H |
| Bật checkbox "Bắt buộc nhập comment" rồi Save | Checkbox ON; lần lưu sau bắt buộc có comment; toast/save thành công theo spec | H |
| Lưu bản ghi khi checkbox ON — có comment hợp lệ | Lưu thành công; comment được lưu | H |
| Tắt checkbox rồi Save | Checkbox OFF; lần lưu sau cho phép bỏ trống comment | M |
| Lưu bản ghi khi checkbox ON — thiếu comment | Error message bắt buộc comment (đúng text spec); không lưu | M |
| Export CSV cấu hình (cột B = flag comment) | File CSV tải về; cột B = `あり` khi ON / `なし` khi OFF | M |
| Import CSV cột B = `あり` / `なし` | Checkbox khớp giá trị import | M |
| [Legacy] Bản ghi/setting tạo trước khi có checkbox — hành vi sau release | Không crash; không bắt buộc comment nếu flag chưa từng bật (default OFF) | L |
| Import CSV cột B giá trị không hợp lệ | Không áp dụng flag sai; error message theo spec | L |
| Header export / permission / UI phụ / biên | Hành vi phụ không chặn luồng chính | L |

```
Mode: viewpoint
Sẵn sàng viết TC: Có
Viewpoint coverage: 10 dòng / Setting comment-required (có Default + Legacy)
TC ước tính: ~14–16 case (H:M:L ≈ 1:2:4); sắp theo màn AT00XX
```

> **Lưu ý:** Dòng **[Default]** đứng trước case “Bật checkbox” — không bỏ qua default lúc release trên hệ thống đã chạy.
---

## 2. Test Case mẫu (map từ Viewpoint)

### Metadata đầu file (map Sheet C1–C4)

| Field | Value |
|-------|-------|
| Module (C1) | Attendance |
| Screen (C2) | AT00XX, AT00YY |
| Creator (C3) | `{{creator_display}}` |
| Screen (C4) | AP00ZZ |

**Precondition chung:**

```text
User=role_setting
screen=AT00XX (Setting)
checkbox.comment_required=OFF (trừ khi TC/[DATA] ghi khác)
// User có quyền Setting; checkbox mặc định OFF trừ khi TC ghi khác
```

### H — mẫu đầy đủ (copy format này)

#### TC-01 | [Default] Checkbox mới = OFF khi chưa setting | H

**Preconditions:** Precondition chung; lý do/tháng **chưa từng** Save checkbox này (`seed.never_configured=true`)

**Test Steps:**

```text
[DATA]
// Kiểm tra default lúc release — chưa từng Save flag
checkbox.comment_required=OFF
seed.never_configured=true

[STEPS]
1. Open screen=AT00XX  // Mở màn Setting AT00XX
2. Click icon=説明  // Mở popup 説明 của lý do test
3. Assert checkbox.comment_required  // Xem trạng thái checkbox mới

[EXPECTED]
1. checkbox.comment_required=OFF  // Default lúc release = OFF (chưa ai bật)
```

#### TC-02 | Bật checkbox và Save | H

**Preconditions:** Precondition chung; `seed.flag=OFF`

**Test Steps:**

```text
[DATA]
// Bật bắt buộc comment rồi Save trên màn Setting
checkbox.comment_required=ON

[STEPS]
1. Open screen=AT00XX  // Mở màn Setting AT00XX
2. Toggle checkbox.comment_required={checkbox.comment_required}  // Bật checkbox "Bắt buộc nhập comment"
3. Click Save  // Nhấn Save để lưu cấu hình
```

**Expected Result:**

```text
[EXPECTED]
1. checkbox.comment_required=ON  // Checkbox vẫn ON sau khi lưu
2. Save=success  // Lưu thành công (toast/message theo spec)
```

#### TC-03 | Lưu bản ghi khi ON — có comment | H

**Preconditions:** flag ON đã Save

**Test Steps:**

```text
[DATA]
// Nhập comment hợp lệ rồi Save khi flag ON
comment=コメントテスト

[STEPS]
1. Open screen=AT00YY  // Mở màn nhập liệu liên quan
2. Input comment={comment}  // Nhập comment = コメントテスト
3. Click Save  // Nhấn Save
```

**Expected Result:**

```text
[EXPECTED]
1. Save=success  // Lưu thành công
2. comment={comment}  // Comment đã được lưu đúng giá trị đã nhập
```

### M / L — cùng format (rút gọn trong bảng; khi gen thật vẫn đủ `//`)

| No. | Title | Priority | Ghi chú format |
|-----|-------|----------|----------------|
| 3 | Tắt checkbox và Save | M | Steps: Toggle OFF + Save; mỗi bước có `//` |
| 4 | Lưu khi ON — thiếu comment | M | Clear comment → Save; Expected `Message=\`...\`  // …` |
| 5 | Export CSV — cột B = ON | M | Export → Open file; assert `csv.col_B=あり` |
| 6 | Import cột B = `あり` | M | Import file → mở lại Setting; checkbox=ON |
| 7–14 | (các case L như trước) | L | Giữ `[DATA]`/`[STEPS]`/`[EXPECTED]` + `//` cùng dòng |

**Đếm Priority:** **H=2 · M=4 · L=8** → **1:2:4**.

### Ví dụ ô Sheet đầy đủ (1 TC)

```text
--- F (Steps) ---
[DATA]
// Lưu comment hợp lệ trên màn nhập liệu
comment=コメントテスト

[STEPS]
1. Open screen=AT00YY  // Mở màn nhập liệu AT00YY
2. Input comment={comment}  // Nhập comment = コメントテスト
3. Click Save  // Nhấn Save

--- J (Expected) ---
[EXPECTED]
1. Save=success  // Lưu thành công
2. comment={comment}  // Comment được lưu đúng
```

---

## 3. Coverage tóm tắt (RTM nhẹ)

| Viewpoint / REQ (tóm tắt) | No. TC |
|---------------------------|--------|
| [Default] checkbox OFF lúc release | 1 |
| Bật checkbox + Save (lõi) | 2 |
| Enforce comment khi ON (happy) | 3 |
| Tắt / thiếu comment / CSV / biên / legacy | 4+ |

---

## 4. Cách dùng example này

- Mode `tc`: **bắt buộc** `auto  // diễn giải` cùng dòng cho mọi step và expected.
- Auto cắt bỏ từ `//`; tester đọc phần sau `//` khi review.
- Sắp TC **theo màn → H/M/L**; có setting mới → TC **[Default]** trước case bật ON.
- Không copy nghiệp vụ mẫu vào ticket thật — chỉ lấy **format**.
- Trước xuất Sheet: [self-check.md](self-check.md) + [tc-automation-format.md](tc-automation-format.md) + [tc-order-and-legacy.md](tc-order-and-legacy.md).
