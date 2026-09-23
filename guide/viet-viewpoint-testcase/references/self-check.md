# Self-check trước khi bàn giao / xuất

Chạy checklist này **sau khi** viết Viewpoint hoặc TC, **trước khi** mode `sheet` hoặc báo Done.  
Tick từng mục; mục Fail → sửa hoặc ghi Blocking/Q&A trước khi xuất.

---

## A. Sau mode `viewpoint`

- [ ] Mỗi dòng Input đủ cụ thể để viết ≥1 TC (không mơ hồ "kiểm tra bình thường").
- [ ] Output quan sát được trên UI/hệ thống (không "hiển thị đúng").
- [ ] Priority theo [format-config.md](format-config.md) (H / M / L).
- [ ] Có Happy path + ít nhất vài dòng negative/edge liên quan scope.
- [ ] **Default lúc release:** có setting/field mới → có dòng kiểm tra giá trị mặc định (trước khi Admin đổi) — [tc-order-and-legacy.md](tc-order-and-legacy.md).
- [ ] **Legacy / data cũ:** có request/setting tồn tại trước feature → có dòng impact (hoặc N/A + lý do).
- [ ] Dòng Viewpoint **nhóm theo MH → 申請種別 (nếu có) → H/M/L** (không xen その他/休暇; không gom mọi H lên đầu).
- [ ] Không trùng dòng; không lẫn out-of-scope.
- [ ] Handoff: "Sẵn sàng viết TC" + ước tính số TC đã ghi.

---

## B. Sau mode `tc` (coverage tối thiểu)

| Nhóm | Pass nếu |
|------|----------|
| Happy path | Mỗi luồng chính in-scope có ≥1 TC |
| Negative / validate | Field **cần validate** có TC + **error message** UI |
| Edge / biên | Có min/max, trống, sai format khi spec có ràng buộc |
| Security cơ bản | Field **không validate**: ≥1 TC XSS/chuỗi dài/không crash (theo SKILL §2) |
| Permission | Nếu spec có phân quyền: ≥1 TC role bị chặn |
| Regression | Scope regression từ study (nếu có) đã có TC hoặc ghi rõ N/A |
| Default lúc release | Setting/field mới: ≥1 TC default ngay sau deploy (chưa Save/chưa đổi) |
| Legacy / data cũ | ≥1 TC impact data/request tạo trước release (hoặc N/A + lý do) |
| Compat setting cũ | Cùng màn có setting khác: ≥1 TC không bị đụng (hoặc N/A) |
| Map Viewpoint | Mỗi dòng Viewpoint H/M đã map ≥1 TC (hoặc lý do Skip) |
| Thứ tự TC | **Theo màn** → trong màn `H→M→L`. **Fail** nếu cả file xếp H rồi M rồi L toàn cục |
| Phân bổ H:M:L | Theo màn/scope: count ≈ **1:2:4** (vd L≈8 → M≈4 → H≈2). Ghi count H/M/L ở output. Lệch rõ → note lý do |
| Reproducible | Steps đánh số, 1 hành động/bước; Expected khớp assert |
| Automation + Review | Có `[DATA]` literal; **mỗi** step/expected dạng `auto  // diễn giải` cùng dòng — xem [tc-automation-format.md](tc-automation-format.md). Thiếu phần auto hoặc thiếu `//` → Fail |
| Metadata C1–C4 | Đầu output có Module=`Attendance`, Screen C2/C4, Creator (placeholder) |
| Không bịa | Không invent business rule / message / **default** ngoài spec → Blocking nếu thiếu |

---

## C. Trước mode `sheet` / xuất CSV

- [ ] Đã đọc [format-config.md](format-config.md) + file cột tương ứng (`tc-csv-columns.md` hoặc `tc-scenario-sheet.md`).
- [ ] **Header C1–C4:** C1=`Attendance`; C2=`{{screen_c2}}` (1..n mã `ATxxxx, ...`); C3=People chip; C4=`{{screen_c4}}` (1..n mã hoặc `-`).
- [ ] Có `{{creator_display}}` / `{{creator_email}}` (hỏi user) — không hard-code vào skill; C3 và cột O cùng nguồn chip.
- [ ] Có danh sách mã MH cho C2/C4 (hỏi user hoặc rút từ Features) — format dấu phẩy.
- [ ] User đã chỉ định tab / file đích.
- [ ] **Confirm** trước khi ghi đè hoặc xóa dòng thừa trên Sheet.
- [ ] Priority và Skip Dev/Stg khớp bảng format-config.
- [ ] Đã đếm H/M/L; tỉ lệ gần **1:2:4** (hoặc có note nếu lệch).

---

## D. Bug Report (mode `bug`)

- [ ] Đủ: Title, Severity, Environment, Preconditions, Steps, Expected, Actual.
- [ ] Không đính PII / dữ liệu khách nếu chưa được phép.

---

## E. Kết luận self-check

```
Self-check: Pass | Pass with notes | Fail
Fail / notes: [liệt kê mục chưa đạt]
Next: xuất sheet / sửa TC / quay phan-tich-tai-lieu
```
