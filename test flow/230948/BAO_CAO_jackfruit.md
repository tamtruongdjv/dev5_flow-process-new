# Báo cáo kiểm thử #230948 — Overlap 休暇申請 ↔ その他申請 (jackfruit)

| Mục | Nội dung |
|---|---|
| Môi trường | `drjoy` / `jackfruit` (web, không gồm mobile AP9005/AP9007) |
| Account | `minh.nguyen+1` (EMP_A + ADMIN_A) · `minh.nguyen+6` (user khác, TC-20, 36) |
| Nguồn TC | `230948-overlap-dayoff-other-viewpoint-testcase.md` (TC-01 → TC-45) |
| Cách tổng hợp | Lấy kết quả **lần chạy gần nhất** của từng TC (lượt đầu, rồi các lượt chạy lại sau khi sửa helper/dữ liệu) |

## 1. Tổng quan

| Kết quả | Số TC |
|---|---|
| PASS | 25 |
| FAIL — message chặn khác spec | 9 |
| FAIL — approve không bị chặn (nghi bug / chưa deploy) | 6 |
| FAIL — cần điều tra thêm | 2 |
| SKIP | 3 |
| **Tổng** | **45** |

## 2. PASS (25)

TC-01, 02, 03, 04, 05, 06, 07, 09, 11, 12, 15, 17, 18, 20, 21, 25, 28, 30, 32, 33, 36, 37, 39, 41, 43.

Ghi chú: TC-07 và TC-09 chỉ có kết quả của lượt đầu (chưa chạy lại).

## 3. FAIL

### 3.1 Chặn đúng nhưng message khác spec (9)

Hệ thống đã chặn đúng, nhưng message hiển thị là message cũ, không phải message SSOT của ticket.

| TC | Màn | Message thực tế | Message spec mong đợi |
|---|---|---|---|
| 13, 14, 19 | AT0024 tạo その他 trùng 休暇 | `休暇申請と時間が重複しているため、申請できません。` | `指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。` |
| 22, 23, 24, 27 | AT0024 tạo 休暇 trùng その他 | `休暇申請と時間が重複しているため、申請できません。` | `指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。` |
| 31, 42 | AT0022 approve | `休暇申請とその他申請の時間が重複しているため、承認できません。` | Message E046 mới (spec) |

Nhận định: có thể jackfruit chưa có bản fix message của ticket, hoặc đây là bug message. Cần dev xác nhận.

### 3.2 Approve không bị chặn dù trùng giờ và flag ON (6)

| TC | Tình huống | Thực tế | Mong đợi |
|---|---|---|---|
| 29 | Approve その他, trùng 休暇 申請中 | Approve thành công | Bị chặn (E046) |
| 34 | Approve その他 legacy | Approve thành công | Bị chặn |
| 35 | Approve その他, partial overlap | Approve thành công | Bị chặn |
| 38 | Approve 休暇, trùng その他 申請中 | Approve thành công | Bị chặn |
| 40 | Approve 終日休, plan trùng その他 | Approve thành công | Bị chặn |
| 44 | Approve 休暇 legacy | Approve thành công | Bị chặn |

Nhận định: nhiều khả năng là bug thật hoặc chưa deploy. Lưu ý TC-31 và TC-42 (đơn kia đã 承認済) lại bị chặn, nên khả năng chức năng chặn chỉ hoạt động khi đơn kia đã được duyệt, còn khi cả hai cùng 申請中 thì không chặn. Cần dev xác nhận.

### 3.3 Cần điều tra thêm (2)

| TC | Hiện tượng | Giả thuyết |
|---|---|---|
| 08 | Import CSV `あり` báo thành công, nhưng đọc lại flag ở tháng hiện tại vẫn OFF | Import có thể áp dụng cho tháng khác, hoặc spec đọc nhầm tháng |
| 26 | Tạo 終日休 bị chặn dù その他 chỉ 18:30–19:00, ngoài giờ plan 09:00–18:00 (message `休暇申請と時間が重複しているため…`, ngày 2027/2/15) | Có thể là bug thật, hoặc ngày được cấp có sẵn 休暇 từ trước |

## 4. SKIP (3)

| TC | Lý do |
|---|---|
| 10 | Cần account bệnh viện thứ 2. Spec đang skip cứng, dù đã có `minhnagoya1` trong `.env` |
| 16 | Spec đang skip, chưa kiểm tra lý do |
| 45 | Không seed được qua UI: tạo 休暇 thứ hai trùng bị chặn ngay ở bước tạo (`AT0024_E003`) |

## 5. Các thay đổi đã thực hiện trong quá trình chạy

| Thay đổi | Lý do |
|---|---|
| `createLeave` chọn lý do `Unpaidmaxlengthhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhhh` (無給休暇, không trừ quỹ) trước khi điền ngày giờ. Có thể đổi bằng biến môi trường `LEAVE_REASON_230948` | Lượt đầu nhiều case bị chặn vì hết quỹ (`休暇残日数を超えているため…`) |
| `setOverlapFlag` đọc lại sau khi lưu, nếu chưa đúng thì vào AT0026 setting lại, tối đa 3 lần | Flag đôi khi chưa kịp cập nhật ngay sau khi lưu (TC-17, 20) |
| `openAt0026Other` chờ dòng 出張 xuất hiện, nếu chưa có thì chọn lại loại その他 | Bảng đôi khi chưa chuyển sang loại その他 (TC-04) |
| TC-04 cập nhật theo md mới: N và N+1 đều ON, N−1 vẫn OFF | md đã đổi, spec cũ còn assert N+1 = OFF |
| Cursor ngày đặt lại về 2026/11/02, sau đó 2027/01/04 | Ngày bị đẩy quá xa làm date picker chậm; ngày cũ đã có dữ liệu |

Chưa sửa bất kỳ assert nghiệp vụ nào (message, kỳ vọng chặn/không chặn).

## 6. Việc còn lại

1. Dev xác nhận 3.1 (message) và 3.2 (approve không chặn).
2. Điều tra TC-08 và TC-26.
3. Quyết định về TC-10 (đã có account `minhnagoya1`) và TC-16.
4. Dọn các file probe tạm trong `tests/drafts/`: `_probe_230948_leave_reason.spec.ts`, `_probe_230948_flag_save.spec.ts`.
5. Chạy `npm run registry:gen-ticket` (TC-04 đã đổi tên).
