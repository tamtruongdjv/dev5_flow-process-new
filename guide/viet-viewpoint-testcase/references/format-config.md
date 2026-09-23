# Format config (SSOT)

Nguồn sự thật duy nhất cho **mã Priority**, **cột xuất**, và quy tắc Skip.  
Đổi template team → sửa file này trước; `tc-csv-columns.md` / `tc-scenario-sheet.md` bổ sung chi tiết layout.

---

## 1. Priority (cột N)

Skill này dùng mã sheet DrJoy mặc định:

| Mã | Nghĩa | Khi nào gán |
|----|--------|-------------|
| **H** | High | Happy path lõi, BR quan trọng, tạo/sửa/xóa dữ liệu, rủi ro cao |
| **M** | Medium | Validation, permission, alternative, edge suy từ BR |
| **L** | Low | Hiếm gặp, UI phụ, confirm/TBD expected |

**Quy tắc:** một TC thuộc nhiều mức → chọn mức **cao nhất** (`H` > `M` > `L`).

Chỉ dùng đúng 3 mã dropdown sheet: **H**, **M**, **L** (優先度 / Priority). Không dùng mã khác.

### Phân bổ số lượng H / M / L theo thời gian môi trường

Thời gian test theo môi trường:

| Quan hệ | Công thức |
|---------|-----------|
| Stg vs Dev | Thời gian **Stg = 1/2** thời gian **Dev** |
| Dev vs Jackfruit | Thời gian **Dev = 1/2** thời gian **Jackfruit** |

→ Jackfruit nhiều thời gian nhất · Dev bằng nửa Jackfruit · Stg bằng nửa Dev (ít nhất).

Case nào **chạy** trên từng môi trường (cột Skip T/W):

| Priority | Jackfruit | Dev | Stg |
|----------|-----------|-----|-----|
| **H** | Chạy | Chạy | Chạy |
| **M** | Chạy | Chạy | **Skip** |
| **L** | Chạy | **Skip** | **Skip** |

**Tỉ lệ số lượng mục tiêu (theo từng màn / scope):**

```text
count(H) : count(M) : count(L)  ≈  1 : 2 : 4
```

| Priority | Tỉ lệ | Ví dụ (tổng 14 case) |
|----------|-------|----------------------|
| **H** | 1 phần | **2** — ít nhất (chạy cả Stg) |
| **M** | 2 phần | **4** — gấp đôi H (chạy Dev, bỏ Stg) |
| **L** | 4 phần | **8** — gấp đôi M (chỉ Jackfruit) |

Nói cách khác: nếu **L ≈ 8** thì **M ≈ 4**, **H ≈ 2**. Scale lớn hơn cùng tỉ lệ (vd ~4 : ~7–8 : ~14–16) khi màn nhiều case hơn.

Mẫu đầy đủ trong [worked-example.md](worked-example.md): **H=2 · M=4 · L=8** (14 TC).

**Khi gán Priority / review phân bổ:**
1. Chốt danh sách TC theo coverage (đúng nghiệp vụ trước).
2. Gán H/M/L theo rủi ro (§ bảng trên).
3. **Đếm lại** theo màn: đưa biên / UI phụ / case hiếm về **L**, validation/alternative về **M**, happy path + BR lõi giữ **H** — sao cho gần **1 : 2 : 4**.
4. Lệch rõ (vd gần như toàn H) → ghi note trong output / self-check; chỉ chấp nhận khi scope quá hẹp hoặc user yêu cầu khác.

> Mục tiêu tỉ lệ phục vụ **khối lượng chạy** khớp thời gian Stg ≪ Dev ≪ Jackfruit — không thay thế tiêu chí rủi ro nghiệp vụ.

---

## 2. Metadata đầu file TC (Markdown) + Header Sheet (C1–C4)

Mọi output TC (Markdown hoặc Sheet) **phải** có khối metadata tương ứng:

| Field | Sheet | Markdown / chat | Giá trị |
|-------|-------|-----------------|--------|
| Module | **C1** | `Module` | **Cố định** `Attendance` |
| Màn hình | **C2** | `Screens (C2)` | `{{screen_c2}}` — **1 hoặc nhiều** mã, VD `AT0026, AT0029, AP0001` |
| Người tạo | **C3** | `Creator` | People chip / `{{creator_display}}` (không hard-code) |
| Màn hình | **C4** | `Screens (C4)` | `{{screen_c4}}` — **1 hoặc nhiều** mã cùng format; không có → `-` |

**Định dạng C2 / C4:** `ATxxxx, ATxxxx, APxxxx...` (dấu phẩy + space). Mỗi ô độc lập, không giới hạn 1 mã.

Mẫu Markdown đầu file:

```markdown
## Metadata
| Field | Value |
|-------|-------|
| Module (C1) | Attendance |
| Screen (C2) | AT0026, AT0029, AP0001 |
| Creator (C3) | {{creator_display}} |
| Screen (C4) | AT0030, AP0002 |
```

Chi tiết điền Sheet: [tc-scenario-sheet.md](tc-scenario-sheet.md) § Header metadata.

## 3. Cột Markdown TC (chat / file .md)

| Cột | Bắt buộc |
|-----|----------|
| No. | Có — số thứ tự toàn bộ |
| Features | Có |
| Sub Features | Có (hoặc `-`) |
| Test Case Title | Có |
| Preconditions | Có — trạng thái trước chạy (ngắn) |
| Test Steps | Có — **`[DATA]` + `[STEPS]`** (xem dưới) |
| Expected Result | Có — **`[EXPECTED]`** assertion |
| Priority | Có — chỉ **H / M / L** (khớp dropdown sheet) |

### Format ô Test Steps / Expected (auto + review)

Không thêm cột Sheet — nhét vào F / J theo [tc-automation-format.md](tc-automation-format.md):

```text
[DATA]
field=value
...

[STEPS]
1. Verb Target={key_or_literal}  // Diễn giải bằng lời cho tester
2. ...
```

```text
[EXPECTED]
1. Submit=blocked  // Hệ thống chặn gửi
2. Message=`exact text from spec`  // Đúng message lỗi theo spec
```

- Mỗi step/assert = **1 dòng** (`auto  // diễn giải`) — bắt buộc.
- Flat CSV: giữ `key=value` và `//`; nối bằng ` / `.
- Import / Sheet: multiline trong ô (Alt+Enter).

Viewpoint:

| Input | Output | Priority |

---

## 4. CSV flat / import (14 cột A–N)

Chi tiết JP/EN: [tc-csv-columns.md](tc-csv-columns.md).

| Cột | Nội dung |
|-----|----------|
| A | No. |
| B | Features (機能名) |
| C | Sub Features (サブ機能名) |
| D | Test Case Title |
| E | Preconditions |
| F | Test Steps |
| G–H | (trống — dành chỗ merge khi import sheet) |
| I | Expected Result |
| J–M | (trống) |
| N | Priority |

- Data từ **hàng 10**.
- Flat: Steps/Expected nối ` / `.
- Import: multiline trong ô (quoted).

---

## 5. Google Sheet TC_Scenario

Chi tiết merge/Creator/Skip + **header C1–C4**: [tc-scenario-sheet.md](tc-scenario-sheet.md).

| Vùng | Nội dung |
|------|----------|
| **C1** | `Attendance` (cố định) |
| **C2** | Màn cần test — 1..n mã: `ATxxxx, ATxxxx, APxxxx...` → `{{screen_c2}}` |
| **C3** | Creator People chip (cùng `{{creator_*}}`) |
| **C4** | Màn cần test — cùng format nhiều mã → `{{screen_c4}}` (không có → `-`) |
| A–E (từ hàng 10) | No., Features, Sub Features, Title, Preconditions |
| F–I | Test Steps (merge; ghi ô F) — **đầu ô = `[DATA]`**, tiếp theo `[STEPS]` |
| J–M | Expected (merge; ghi ô J) — khối `[EXPECTED]` |
| N | Priority H / M / L |
| O | Creator — People chip từng dòng TC |
| T | Dev Skip (công thức theo N) |
| W | Stg Skip (công thức theo N) |

### Skip theo Priority (mặc định)

| N | T (Dev) | W (Stg) | Ý nghĩa môi trường |
|---|---------|---------|-------------------|
| H | (trống) | (trống) | Chạy Jackfruit + Dev + Stg |
| M | (trống) | Skip | Chạy Jackfruit + Dev; **bỏ Stg** |
| L | Skip | Skip | Chỉ Jackfruit; **bỏ Dev & Stg** |

Công thức khớp phân bổ H:M:L ≈ **1:2:4** (Stg = ½ Dev, Dev = ½ Jackfruit) — xem §1.

```
T10: =IF($N10="L","Skip","")
W10: =IF(OR($N10="M",$N10="L"),"Skip","")
```

---

## 6. Placeholder bắt buộc (không hard-code)

| Placeholder | Ý nghĩa |
|-------------|---------|
| `{{creator_display}}` | Tên hiển thị People chip (C3 + cột O) |
| `{{creator_email}}` | Email gắn chip |
| `{{screen_c2}}` | Danh sách MH → ô **C2** (nhiều mã: `AT0026, AT0029, AP0001`) |
| `{{screen_c4}}` | Danh sách MH → ô **C4** (cùng format; trống → `-`) |
| `{{sheet_tab}}` | Tab đích (vd `TC_Scenario`) |
| `{{spreadsheet_url}}` | Link sheet user cung cấp |

Không commit giá trị thật (tên/email) vào skill / references dùng chung. `Attendance` ở C1 là hằng số module, không phải PII.

---

## 7. Cách tùy biến nhanh

1. Đổi ngưỡng gán H/M/L → sửa §1 (vẫn chỉ 3 mã H, M, L).  
2. Đổi Module mặc định (C1) khác `Attendance` → sửa §2 + `tc-scenario-sheet.md` (chỉ khi user/team yêu cầu).  
3. Đổi thứ tự/tên cột CSV → sửa §4 + `tc-csv-columns.md`.  
4. Đổi merge/Skip Sheet → sửa §5 + `tc-scenario-sheet.md`.  
5. Chạy lại [self-check.md](self-check.md) mục C trước khi xuất.
