# Google Sheet — TC_Scenario (template DrJoy)

Dùng khi mode `sheet` và nhập TC trực tiếp lên Google Sheet (vd: tab `TC_Scenario`, `TC_Scenario_Cursor`). Data TC bắt đầu từ **hàng 10**.

## Header metadata (cột C, hàng 1–4) — bắt buộc khi xuất TC

Điền **trước** hoặc cùng lúc với data TC. Không bỏ trống C1/C3; C2/C4 lấy từ phạm vi test.

| Ô | Nội dung | Quy tắc |
|---|----------|---------|
| **C1** | Module / product | **Cố định:** `Attendance` — không đổi trừ khi user chỉ định khác |
| **C2** | Màn hình cần test | **Một hoặc nhiều** mã MH, phân tách bằng dấu phẩy + khoảng trắng. VD: `AT0026, AT0029, AP0001`. Hỏi user nếu chưa rõ |
| **C3** | Người tạo file | **People chip** — cùng quy tắc Creator (`{{creator_display}}` / `{{creator_email}}`). Không plain text |
| **C4** | Màn hình cần test | Giống C2 — **một hoặc nhiều** mã MH dạng `ATxxxx, ATxxxx, APxxxx...`. Không có màn nào cho ô này → `-` |

**Cách điền C3 (chip):**
- Không hard-code tên/email vào skill.
- Ưu tiên: copy People chip từ ô mẫu đã có (vd O10 hoặc ô chip sẵn trên sheet) → dán vào **C3**.
- API: `copyPaste` từ ô chip mẫu sang C3 (không ghi chuỗi `@email`).

**C2 / C4 — định dạng & nguồn:**
- Format chuẩn: `CODE1, CODE2, CODE3` (mã MH/AP, dấu phẩy, có khoảng trắng sau phẩy).
- Mỗi ô độc lập: C2 và C4 **đều** có thể chứa nhiều màn (không giới hạn 1 mã/ô).
- Nguồn: (1) user liệt kê; hoặc (2) rút unique từ Features / phạm vi Viewpoint rồi chia hợp lý vào C2 và C4 (vd nhóm MH chính → C2, nhóm còn lại / related → C4).
- Chỉ có danh sách cho một ô → điền C2, C4 = `-`.
- Không dùng dấu `/` làm separator chính — dùng **dấu phẩy** theo convention team.

> SSOT placeholder: [format-config.md](format-config.md) § Header sheet.

## Layout cột data TC (từ hàng 10)

| Cột | Nội dung | Ghi chú |
|-----|----------|---------|
| A–E | No., Features, Sub Features, Title, Preconditions | Giữ nguyên |
| F–I | Test Steps | **Gộp ô** F–I mỗi dòng TC |
| J–M | Expected Result | **Gộp ô** J–M mỗi dòng TC |
| N | Priority (H / M / L) | Dropdown |
| O | Creator | **People chip** (xem bên dưới) |
| T | Dev | Công thức Skip theo N |
| W | Stg | Công thức Skip theo N |

## Style Steps / Expected trong sheet

- Ô **F (Steps):** `[DATA]` (`key=value`) rồi `[STEPS]`. Mỗi step = **1 dòng:** `N. Verb Target=Value  // diễn giải`.
- Ô **J (Expected):** `[EXPECTED]`. Mỗi assert = **1 dòng:** `N. Submit=blocked  // …` / `Message=\`...\`  // …`.
- Parser/auto cắt bỏ từ `//` đến hết dòng; tester đọc phần sau `//` khi review.
- **Thứ tự dòng TC:** MH (`Features`) → `申請種別` nếu có (không xen その他/休暇) → H→M→L — [tc-order-and-legacy.md](tc-order-and-legacy.md).
- Không nối bằng ` / ` như flat CSV (trừ khi user xin flat CSV).
- Chi tiết: [tc-automation-format.md](tc-automation-format.md).

## Gộp ô (merge) — bắt buộc mỗi dòng TC

- **F–I** → ghi Steps vào ô **F** (top-left của vùng merge).
- **J–M** → ghi Expected vào ô **J** (top-left của vùng merge).

## Cột O — Creator (People chip)

- **Không hard-code** tên/email cá nhân trong skill dùng chung.
- Trước khi fill: hỏi user (hoặc đọc config local đã gitignore) lấy:
  - `{{creator_display}}` — tên hiển thị trên People chip
  - `{{creator_email}}` — email công ty gắn chip
- **Không** nhập plain text dạng `@email` vào cột O — sẽ không ra People chip.
- Cách làm: giữ **1 ô mẫu** (vd O10) đã có chip đúng của **người đang chạy** → **copy** sang toàn bộ cột O các dòng có TC **và sang ô C3** (API: `copyPaste` từ ô mẫu).

## Cột T (Dev) và W (Stg) — công thức theo Priority (cột N)

| N (Priority) | T (Dev) | W (Stg) | Chạy trên |
|--------------|---------|---------|-----------|
| **H** | *(trống)* | *(trống)* | Jackfruit + Dev + Stg |
| **M** | *(trống)* | **Skip** | Jackfruit + Dev |
| **L** | **Skip** | **Skip** | Chỉ Jackfruit |

Phân bổ số lượng H:M:L ≈ **1:2:4** (vd H≈2, M≈4, L≈8) — xem [format-config.md](format-config.md) §1.

Công thức mẫu (dòng 10 — kéo xuống các dòng TC):

```
T10: =IF($N10="L","Skip","")
W10: =IF(OR($N10="M",$N10="L"),"Skip","")
```

## An toàn khi ghi / xóa Sheet (bắt buộc)

- Chỉ ghi tab user chỉ định (vd `TC_Scenario`, `TC_Scenario_Cursor`); không đụng tab khác.
- Trước khi **Delete** dòng thừa hoặc ghi đè vùng TC đã có dữ liệu: **hỏi xác nhận** user (phạm vi hàng/cột sẽ xóa hoặc ghi đè).
- Không commit credentials, token OAuth, hay PII (tên/email thật, dữ liệu khách) vào skill / file dùng chung.

## Dọn dòng thừa — sau khi nhập xong TC

- Xác định **dòng TC cuối** (dòng có No. lớn nhất, vd hàng 49 cho 40 TC).
- Sau khi user xác nhận: **Delete** mọi dòng trống / placeholder **bên dưới** dòng TC cuối (vd hàng 50+).
- Cập nhật **Number of case** (ô summary, thường cột G hàng 5–6) = tổng số TC.

## Checklist post-fill Google Sheet

1. **Header C1–C4:** C1=`Attendance`; C2/C4 = màn cần test; C3 = People chip người tạo file.
2. Data TC từ hàng 10, đủ số case.
3. Merge F–I, J–M từng dòng.
4. Cột O: People chip theo `{{creator_display}}` / `{{creator_email}}` (cùng nguồn với C3; không hard-code trong skill).
5. Cột T, W: công thức Skip theo N.
6. Đã xác nhận user → xóa dòng thừa dưới TC cuối.
7. Copy format (border, row height) dòng cuối nếu khác các dòng trên.
