---
name: viet-viewpoint-testcase
description: >
  Giai đoạn 2 — viết/review Viewpoint, Test Case chi tiết (format auto+review:
  [DATA]/[STEPS]/[EXPECTED] với // diễn giải cùng dòng), xuất CSV/Google Sheet TC, hoặc Bug Report.
  Mode: viewpoint | tc | sheet | bug (hỏi nếu user không nói rõ).
  Use when user asks to write or review Viewpoint, Test Case, export TC to CSV/Sheet, write Bug Report,
  or mentions viewpoint, TC, test case, review testcase, review TC, TC_Scenario, bug report.
  Do NOT use for REQ study / IPO / Q&A / logic review vs spec — use skill phan-tich-tai-lieu (giai đoạn 1).
---

# Viewpoint & Test Case

## 0. Phạm vi (Scope)

### In scope (CHỈ làm những việc sau)

- Viết **Viewpoint** (bảng Input | Output | Priority).
- Viết **Test Case** chi tiết: Positive, Negative, Edge, Security/Validation cơ bản.
- **Review chi tiết** Viewpoint đã có: wording, format từng dòng, map sang TC, coverage deliverable.
- **Review chi tiết** Test Case đã có: steps, expected, priority, reproducibility, thiếu case.
- Xuất **CSV / Google Sheet** test case (khi user yêu cầu).
- Viết **Bug Report** chuẩn.



### Out of scope (TUYỆT ĐỐI KHÔNG làm)

- Study REQ từ đầu: IPO, ma trận combo, state transition, study report đầy đủ → `phan-tich-tai-lieu` (giai đoạn 1).
- Review Viewpoint chỉ về **logic vs REQ / thiếu coverage nghiệp vụ / Q&A blocking** → `phan-tich-tai-lieu`.
- Đề xuất hướng test dạng risk area (không viết deliverable) → `phan-tich-tai-lieu`.



### Phân chia Review Viewpoint


| Loại review                                              | Dùng                 |
| -------------------------------------------------------- | --------------------- |
| Logic vs REQ, thiếu coverage, mâu thuẫn spec, Q&A        | `phan-tich-tai-lieu` |
| Format dòng, wording, map Viewpoint → TC, thiếu priority | Skill này            |


Khi user yêu cầu **chỉ study / phân tích tài liệu** → dừng, chuyển `phan-tich-tai-lieu`.

### Input mode (chọn 1 — bắt buộc trước khi làm)

Xác định mode từ yêu cầu user. **Không rõ → hỏi 1 câu** rồi mới chạy. Chỉ làm đúng phạm vi mode; không tự mở rộng sang mode khác trừ khi user yêu cầu thêm.


| Mode        | Khi nào                    | Làm gì                                                                                                                                                                                                                                                   | Không làm                                                                       |
| ----------- | --------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| `viewpoint` | Viết / review Viewpoint    | Bảng Input | Output | Priority (mục 1.1, 1.3, 4A); handoff sẵn sàng TC                                                                                                                                                                                   | Không viết TC chi tiết, CSV/Sheet, Bug                                          |
| `tc`        | Viết / review Test Case    | Map Viewpoint→TC hoặc từ spec; bảng TC (mục 1.2, 1.3, 4B) theo [tc-automation-format.md](references/tc-automation-format.md)                                                                                                                              | Không viết lại Viewpoint đầy đủ; không xuất Sheet trừ khi user gọi thêm `sheet` |
| `sheet`     | Xuất CSV / Google Sheet TC | Đọc [format-config.md](references/format-config.md) + [tc-csv-columns.md](references/tc-csv-columns.md) và/hoặc [tc-scenario-sheet.md](references/tc-scenario-sheet.md); chạy [self-check.md](references/self-check.md) mục C; hỏi Creator + tab nếu cần | Không viết mới toàn bộ TC từ đầu nếu user chỉ đưa TC sẵn để xuất                |
| `bug`       | Viết Bug Report            | Template mục 4D                                                                                                                                                                                                                                          | Không viết Viewpoint/TC/Sheet                                                   |


**Mode kết hợp** (chỉ khi user nói rõ, vd "viết Viewpoint rồi TC"): chạy lần lượt `viewpoint` → `tc` (→ `sheet` nếu có yêu cầu xuất). Ghi rõ chuỗi mode đã chọn ở đầu output.

**Gợi ý nhận diện nhanh:** "viewpoint" / "bảng Input Output" → `viewpoint`; "test case" / "TC" / "steps expected" / "review testcase" / "review TC" → `tc`; "xuất sheet" / "CSV" / "TC_Scenario" → `sheet`; "bug report" / "báo lỗi" → `bug`.

### Input khuyến nghị theo mode

- Chung: study report / phạm vi / IPO / Q&A đã chốt từ giai đoạn 1 (nếu có). Nếu REQ còn mơ hồ → Q&A blocking; đề xuất quay study hoặc confirm BA **trước** khi viết thêm.
- `tc` / `sheet`: Viewpoint đã approve (hoặc user cung cấp Viewpoint/TC sẵn); **đọc** [tc-automation-format.md](references/tc-automation-format.md) trước khi viết/xuất Steps.
- `sheet`: link Sheet + tên tab; `{{creator_display}}` / `{{creator_email}}`; `{{screen_c2}}` / `{{screen_c4}}` (hỏi nếu chưa có); đọc references tương ứng. Header Sheet: C1=`Attendance`, C2/C4=màn, C3=chip Creator.
- `bug`: môi trường, bước tái hiện, expected/actual (hỏi phần thiếu).

---



## 1. Quy trình Viết Viewpoint & Test Case



### 1.1 Viết Viewpoint (khi chưa có Viewpoint)

1. **Đọc input** — study report, PRD, mockup, hoặc spec user cung cấp.
2. **Chốt phạm vi** — in scope / out of scope (kế thừa từ study nếu có).
3. **Liệt kê Input–Output** — mỗi dòng = 1 hành vi kiểm thử có thể map sang ≥1 TC. **Nhóm theo màn**; trong mỗi màn ưu tiên dòng **default lúc release** + **legacy/data cũ** trước khi liệt kê “bật setting mới → happy path” — xem [tc-order-and-legacy.md](references/tc-order-and-legacy.md).
4. **Gán Priority** — theo [format-config.md](references/format-config.md): H/M/L theo rủi ro **và** tỉ lệ số lượng ≈ **1:2:4** (vd L≈8 → M≈4 → H≈2; **Stg = ½ Dev**, **Dev = ½ Jackfruit** về thời gian).
5. **Sắp xếp dòng Viewpoint** — theo **màn** (không gom mọi H lên đầu); trong cùng màn có thể H trước M/L.
6. **Cross-check** — happy path, negative, edge, regression, **default release**, **legacy**; không trùng dòng.
7. **Self-check** — [self-check.md](references/self-check.md) mục A.
8. **Handoff** — xác nhận sẵn sàng viết TC (mục 5).


### 1.2 Viết Test Case (từ Viewpoint hoặc spec)

1. **Map Viewpoint → TC** — mỗi dòng Viewpoint có thể tách thành 1+ TC nếu cần (positive/negative riêng). Tham khảo mẫu: [worked-example.md](references/worked-example.md).
2. **Chốt Test Data trước** — bảng/`[DATA]` dạng `key=value` (literal sẵn chạy). Không để data lẫn trong câu văn step. SSOT format: [tc-automation-format.md](references/tc-automation-format.md).
3. **Viết Preconditions** — chỉ trạng thái trước khi chạy (account, flag đã Save, seed tồn tại); số liệu seed → `existing.*` trong `[DATA]`. Case legacy: `seed.created_before_release=true` / data cũ rõ ràng.
4. **Viết Steps (`[STEPS]`)** — mỗi bước **1 dòng:** `N. Verb Target=Value  // diễn giải cho tester`. Không nhồi BR/expected vào phần sau `//`.
5. **Viết Expected (`[EXPECTED]`)** — mỗi assert **1 dòng:** `N. target=value  // diễn giải ngắn`.
6. **Gán Priority** — khớp Viewpoint / [format-config.md](references/format-config.md); sau cả bộ TC, **đếm H/M/L** và điều chỉnh về ≈ **1:2:4** theo màn.
7. **Sắp xếp TC (bắt buộc)** — **MH trước** → nếu 1 MH có nhiều `申請種別` (その他 / 休暇…) thì **nhóm theo loại request (không xen kẽ)** → trong nhóm mới `H → M → L`. **Cấm** H→M→L toàn cục. Chi tiết: [tc-order-and-legacy.md](references/tc-order-and-legacy.md).
8. **Self-check** — [self-check.md](references/self-check.md) mục B (coverage + thứ tự màn + default/legacy + automation).
9. **Review nội bộ** — đủ coverage Viewpoint; không bịa business rule chưa spec; step/data đủ để viết auto test không cần hỏi lại.



### 1.3 Review Viewpoint / TC (deliverable)

- **Viewpoint:** thiếu dòng, trùng dòng, Output mơ hồ, Priority sai, không map được sang TC; thiếu **default lúc release** / **legacy** khi có setting hoặc data cũ; sắp xếp gom mọi H lên đầu (sai — phải theo màn).
- **TC:** step không reproduce được; **thiếu `[DATA]`**; step/expected **thiếu `//` diễn giải**; thứ tự **H→M→L toàn cục** thay vì **màn → H→M→L**; thiếu case default setting mới; expected thiếu message exact; thiếu negative/regression; data "vd/ngày X".

---



## 2. Nguyên tắc Kiểm thử

- **Tư duy phản biện:** REQ mơ hồ → Q&A blocking; không tự bịa luồng nghiệp vụ.
- **Bao phủ:** Không bỏ Happy Path; ưu tiên unhappy path / edge case.
- **Hệ thống đang chạy:** Có setting/field mới → case **default lúc release**; có data/request cũ → case **legacy impact**; không chỉ “bật flag mới rồi test happy” — xem [tc-order-and-legacy.md](references/tc-order-and-legacy.md).
- **Thứ tự TC:** **MH → 申請種別 (nếu có) → H→M→L** (không H toàn cục; không xen その他/休暇).
- **Tính khả thi:** Steps cụ thể — tester khác reproduce được không cần hỏi thêm.
- **Automation + Review:** Data tách `[DATA]`; mỗi step/expected = `auto  // diễn giải` cùng dòng — xem [tc-automation-format.md](references/tc-automation-format.md).
- **Risk areas từ study** (giai đoạn 1) là input khi viết Viewpoint — không viết lại study report.



### Validation Handling


| Loại field         | Cách viết TC                                                                                                                                                   |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Cần Validate**   | Negative tối đa: required, format, min/max length, sai kiểu. **Bắt buộc** có TC kiểm tra **Error Message** trên UI.                                            |
| **Không Validate** | Happy path (nhập tự do / bỏ trống → save OK). **Bắt buộc** 1–2 TC kẻ phá hoại: XSS `<script>`, SQL injection cơ bản, chuỗi > 5000 ký tự — đảm bảo không crash. |


---



## 3. Góc nhìn khi Viết Viewpoint / TC

Đánh giá từ ít nhất 4 góc độ; phản ánh vào Viewpoint hoặc TC tương ứng:

- **End-User:** UI/UX, luồng thao tác, error message dễ hiểu.
- **Attacker/Abuser:** dữ liệu rác, số âm, ký tự đặc biệt, spam click.
- **Role-based:** user thường truy cập chức năng admin; lộ dữ liệu.
- **Environment:** mạng chậm/rớt, mobile viewport nhỏ.

---



## 4. Định dạng Đầu ra



### A. Viewpoint (Markdown Table)

| Input | Output | Priority |

**Quy tắc:**

- **Input:** điều kiện / hành động / data — đủ cụ thể để viết TC.
- **Output:** kết quả mong đợi trên UI hoặc hệ thống — không mơ hồ ("hiển thị đúng").
- **Priority:** theo [format-config.md](references/format-config.md) (mặc định H / M / L).
- Mẫu đầy đủ: [worked-example.md](references/worked-example.md).



### B. Test Case (Markdown Table)

**Đầu file / đầu output — bắt buộc** (map Sheet C1–C4):


| Field        | Value                                                  |
| -------------- | --------------------------------------------------------- |
| Module (C1)  | `Attendance`                                           |
| Screen (C2)  | `{{screen_c2}}` — VD `AT0026, AT0029, AP0001`          |
| Creator (C3) | `{{creator_display}}` (People chip trên Sheet)         |
| Screen (C4)  | `{{screen_c4}}` — nhiều mã cùng format; không có → `-` |


Chi tiết: [format-config.md](references/format-config.md) § Metadata.

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |

**Quy tắc (auto + review — bắt buộc):**

- **Test Steps (ô F):** `[DATA]` rồi `[STEPS]` — chi tiết [tc-automation-format.md](references/tc-automation-format.md).
  - `[DATA]`: `key=value` literal; optional dòng `//` tóm tắt bộ data.
  - `[STEPS]`: mỗi bước = `N. Verb Target=Value  // diễn giải` (vd `1. Input Start={start}  // Nhập giờ bắt đầu = 09:30`).
- **Expected Result (ô J):** `[EXPECTED]` — mỗi assert = `N. target=value  // diễn giải` (vd `1. Submit=blocked  // Hệ thống chặn gửi`).
- **Preconditions:** trạng thái trước chạy + trỏ seed trong `[DATA]`; có thể thêm `//` ngắn; gộp "Precondition chung" khi lặp.
- **Cấm:** chỉ văn xuôi không có phần auto; chỉ auto không có `//`; data "ngày X/vd"; Expected "hiển thị đúng" không literal; **không** dùng `note:` tách dòng (format cũ).
- **Thứ tự dòng TC:** `Features`/MH → `申請種別` (khi 1 MH nhiều loại) → `H → M → L` ([tc-order-and-legacy.md](references/tc-order-and-legacy.md)).
- Cột & Priority SSOT: [format-config.md](references/format-config.md).



### C. CSV / Google Sheet (mode `sheet`)

**Trước khi xuất:** đọc SSOT + layout — không đoán cột; chạy self-check mục C.


| Nhu cầu                                   | Đọc file                                                           |
| -------------------------------------------- | ---------------------------------------------------------------------- |
| SSOT Priority / cột / Skip / header C1–C4 | [references/format-config.md](references/format-config.md)         |
| Xuất **CSV** (flat / import)              | [references/tc-csv-columns.md](references/tc-csv-columns.md)       |
| Ghi **Google Sheet** TC_Scenario          | [references/tc-scenario-sheet.md](references/tc-scenario-sheet.md) |
| Checklist trước xuất                      | [references/self-check.md](references/self-check.md)               |


Tóm tắt nhanh:

- **Header:** C1=`Attendance` · C2/C4=danh sách mã MH (`ATxxxx, ATxxxx, APxxxx...`) · C3=People chip người tạo file.
- Data từ hàng 10; merge F–I / J–M; Creator chip cột O; Skip cột T/W; xác nhận trước khi xóa dòng thừa.
- Hỏi `{{screen_c2}}` / `{{screen_c4}}` nếu chưa có (mỗi ô có thể nhiều mã, cách nhau bằng dấu phẩy).



### D. Bug Report


| Trường                 | Nội dung                                                                              |
| ------------------------- | ------------------------------------------------------------------------------------------ |
| **Title**              | [Màn hình/Feature] — mô tả ngắn lỗi                                                   |
| **Severity**           | Critical / Major / Minor / Trivial                                                    |
| **Environment**        | URL, build, browser, account/role                                                     |
| **Preconditions**      | Điều kiện trước khi reproduce                                                         |
| **Steps to Reproduce** | Đánh số, cụ thể                                                                       |
| **Expected**           | Hành vi đúng theo spec                                                                |
| **Actual**             | Hành vi thực tế                                                                       |
| **Attachment**         | Screenshot, video, log (nếu có) — không đính kèm PII/dữ liệu khách nếu chưa được phép |


---



## 5. Handoff & Escalate



### Khi REQ chưa đủ để viết TC

```
Blocking: [Q&A cần BA/PO/Dev trả lời]
Đề xuất: quay `phan-tich-tai-lieu` hoặc confirm BA trước khi viết thêm TC.
```



### Sau khi hoàn thành Viewpoint

```
Mode: viewpoint
Sẵn sàng viết TC: [Có / Chưa]
Viewpoint coverage: [số dòng / nhóm chức năng]
TC ước tính: [N case từ map Viewpoint]
```



### Tài liệu tham khảo (references)


| File                                                    | Khi nào đọc                                                         |
| ---------------------------------------------------------- | -------------------------------------------------------------------- |
| [format-config.md](references/format-config.md)         | Priority, header C1–C4, cột Markdown/CSV/Sheet, placeholder Creator |
| [tc-automation-format.md](references/tc-automation-format.md) | **Mode `tc`/`sheet`** — `[DATA]` / `[STEPS]` / `[EXPECTED]` + `//` cùng dòng (auto + review) |
| [tc-order-and-legacy.md](references/tc-order-and-legacy.md) | Thứ tự **MH → 申請種別 → H/M/L**; **default** + **legacy** |
| [self-check.md](references/self-check.md)               | Trước handoff Viewpoint / xong TC / trước xuất sheet                |
| [worked-example.md](references/worked-example.md)       | Mẫu Viewpoint + 14 TC (H:M:L = 2:4:8) + RTM nhẹ                     |
| [tc-csv-columns.md](references/tc-csv-columns.md)       | Mode `sheet` → CSV                                                  |
| [tc-scenario-sheet.md](references/tc-scenario-sheet.md) | Mode `sheet` → Google Sheet TC_Scenario                             |
