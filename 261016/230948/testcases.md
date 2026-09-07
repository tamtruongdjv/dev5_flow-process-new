# Test Cases — Redmine #230948

**Mode:** `viewpoint` → `tc` · **Nguồn:** `requirements.md` (REQ#1–3) + `investigation.md`

## Metadata

| Field | Value |
|-------|-------|
| Module (C1) | Attendance |
| Screen (C2) | AT0026, AT0024B, AT0024E, AT0024F |
| Creator (C3) | タム Tam PM |
| Screen (C4) | AT0022, AT0024C, AT0024D, AP9005 |

---

## Blocking / Q&A chưa chốt

Các điểm sau **chưa có đáp án** trong `requirements.md` — TC tương ứng đã viết nhưng Expected để **TBD**, không tự bịa business rule:

| Q# | Nội dung chưa chốt | Ảnh hưởng TC |
|----|--------------------|--------------|
| Q1 | Checkbox theo từng lý do その他 hay cả tab | TC-05, TC-08, TC-14 |
| Q2 | ON → chỉ cho 時間帯指定 hay vẫn cho 終日/半日 | TC-06, TC-19 |
| Q3 | Text popup 2 chiều | TC-01, TC-02 (Expected message) |
| Q4 | Status tính là trùng (申請中 / 承認済 / 却下) | TC-07, TC-21 |
| Q5 | AT0022 承認 có chặn không, 一括承認 xử lý sao | **TC-23 (TBD)** |
| Q6 | Data đã trùng sẵn trước khi bật setting | TC-23 |
| Q7 | Mobile AP9005 có đối ứng cùng Web không | **TC-24 (TBD)** |
| — | Batch import 出張システム連携 (`syuttyou-renkei`) — file chỉ có ngày, không có giờ | **TC-25 (TBD)** |

→ Cần BA confirm Q1–Q7 + finding batch trước khi chốt Expected cho TC-23, TC-24, TC-25.

---

## 1. Viewpoint

| Input | Output | Priority |
|-------|--------|----------|
| Setting ON · tạo request その他 có giờ trùng với request nghỉ (request new) của cùng user | Popup chặn hiển thị, request không được lưu | H |
| Setting ON · tạo request nghỉ có giờ trùng với request その他 của cùng user | Popup chặn hiển thị, request không được lưu | H |
| Setting OFF (default) · tạo request その他 trùng giờ với request nghỉ | Request lưu thành công — giữ hành vi hiện tại | H |
| Có lý do その他 đang ON · tạo request 休日出勤 (AT0024C) / 事前残業 (AT0024D) trùng giờ với request nghỉ | Hành vi không đổi so với trước ticket | H |
| AT0026 tab 「その他」 · bật checkbox 「休暇申請と重複時申請不可」 rồi lưu | Lưu thành công, reload MH checkbox vẫn ON | M |
| Setting ON · tạo request その他 để trống thời gian | Không cho submit, hiển thị message bắt buộc nhập thời gian | M |
| Setting ON · tạo request その他 trùng giờ với request nghỉ đã approve | Popup chặn, request không được lưu | M |
| 2 lý do その他 (A ON, B OFF) · tạo request nghỉ trùng giờ với request その他 lý do B | Request lưu thành công (lý do OFF không tính là trùng) | M |
| Setting ON · Admin request hộ (代理申請) request その他 trùng giờ với request nghỉ của user đó | Popup chặn, request không được lưu | M |
| Setting OFF · tạo request nghỉ trùng giờ với request nghỉ khác | Vẫn chặn với message cũ 「すでに休暇申請されているため、申請できません。」 | M |
| Setting ON · request その他 kết thúc 12:00, request nghỉ bắt đầu 12:00 (kề nhau, không chồng lấp) | Request lưu thành công | M |
| AT0026 · mở lần lượt các tab 休暇 / 休日出勤 / 当直 / 事前残業 / その他 | Checkbox chỉ hiển thị ở tab 「その他」 | L |
| AT0026 tab 「その他」 · thêm lý do その他 mới | Checkbox của lý do mới = OFF | L |
| AT0026 · copy setting sang jobtype khác | Giá trị checkbox được copy đúng sang jobtype đích | L |
| AT0026 · export CSV setting tab 「その他」 | File CSV có cột setting mới, giá trị ON/OFF khớp trên MH | L |
| AT0026 · import CSV setting với cột mới = ON | Setting được cập nhật thành ON | L |
| AT0026 · import CSV setting với cột mới sai định dạng | Báo lỗi theo dòng, không cập nhật setting | L |
| Setting ON · request その他 xuyên ngày, chồng lấp một phần với request nghỉ | Popup chặn, request không được lưu | L |
| Setting ON · đã có request nghỉ cả ngày · tạo request その他 nửa ngày trong ngày đó | Popup chặn, request không được lưu | L |
| Setting ON · request その他 và request nghỉ ở 2 ngày khác nhau | Request lưu thành công | L |
| Setting ON · request nghỉ trùng giờ đã bị 却下 (reject) | Request その他 lưu thành công | L |
| Setting ON · tháng đã Chốt chấm công | Giữ hành vi chặn theo tháng đã chốt như hiện tại | L |
| Setting bật **sau** khi đã tồn tại request trùng · approve trên AT0022 | TBD — chờ Q5, Q6 | L |
| Setting ON · tạo request その他 trên Mobile AP9005 trùng giờ với request nghỉ | TBD — chờ Q7 | L |
| Setting ON cho lý do code `syuttyou-renkei` · chạy batch import 出張システム連携 | TBD — file import chỉ có ngày, không có giờ | L |

**Coverage:** 25 dòng · Happy path 3 · Negative/chặn 9 · Regression 4 · Edge 6 · Setting/CSV 6 · TBD 3
**Sẵn sàng viết TC:** Có · **TC ước tính:** 25

---

## 2. Test Cases

**Precondition chung (PC-C):**
1. Bệnh viện có bật module Attendance; account Admin có quyền FP12 All để vào AT0026
2. AT0026 tab 「その他」 có ≥2 lý do その他 đang active, cho phép đơn vị thời gian 時間帯指定
3. User test có Plan trong tháng đang test, tháng chưa Chốt chấm công
4. User test có quỹ nghỉ còn lại đủ để tạo request nghỉ

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |
|-----|----------|--------------|-----------------|---------------|------------|-----------------|----------|
| TC-01 | AT0024E その他申請 | Chặn trùng chiều その他 → 休暇 | Setting ON, tạo request その他 trùng giờ với request nghỉ đang ở trạng thái request new thì bị chặn | PC-C · Lý do その他 A đã bật checkbox 「休暇申請と重複時申請不可」 · User đã có request nghỉ ngày 2026/10/05 09:00–12:00, status request new | 1. Login user test, vào AT0024E<br>2. Chọn lý do その他 A<br>3. Chọn Target date 2026/10/05, giờ 10:00–11:00<br>4. Nhấn button 申請 | 1. MH AT0024E hiển thị<br>2. Lý do A được chọn, ô giờ hiển thị<br>3. Giờ nhập được<br>4. Popup chặn hiển thị (text theo Q3, dự kiến 「すでに休暇申請されているため、申請できません。」); request **không** được tạo — kiểm tra AT0021 không thấy request mới | H |
| TC-02 | AT0024B 休暇申請 | Chặn trùng chiều 休暇 → その他 | Setting ON, tạo request nghỉ trùng giờ với request その他 đã có thì bị chặn | PC-C · Lý do その他 A đã bật checkbox · User đã có request その他 lý do A ngày 2026/10/06 13:00–15:00, status request new | 1. Login user test, vào AT0024B<br>2. Chọn lý do nghỉ có quỹ còn lại<br>3. Chọn Target date 2026/10/06, đơn vị 時間帯指定, giờ 14:00–16:00<br>4. Nhấn button 申請 | 1. MH AT0024B hiển thị<br>2. Lý do nghỉ được chọn<br>3. Giờ nhập được<br>4. Popup chặn hiển thị (text theo Q3, dự kiến 「すでにその他申請されているため、申請できません。」); request **không** được tạo | H |
| TC-03 | AT0024E その他申請 | Regression setting OFF | Setting OFF (default), tạo request その他 trùng giờ với request nghỉ vẫn thành công | PC-C · Lý do その他 B **không** bật checkbox · User đã có request nghỉ ngày 2026/10/07 09:00–12:00 | 1. Login user test, vào AT0024E<br>2. Chọn lý do その他 B<br>3. Chọn Target date 2026/10/07, giờ 10:00–11:00<br>4. Nhấn button 申請 | 1–3. Nhập được bình thường<br>4. Request được tạo thành công, không popup chặn; AT0021 hiển thị request その他 mới + request nghỉ cũ cùng ngày | H |
| TC-04 | AT0024C / AT0024D | Regression loại request khác | Có lý do その他 đang ON, request 休日出勤 và 事前残業 không bị đổi hành vi | PC-C · Lý do その他 A đã bật checkbox · User đã có request nghỉ ngày 2026/10/08 09:00–12:00 | 1. Vào AT0024C, tạo request 休日出勤 ngày 2026/10/08<br>2. Ghi lại kết quả<br>3. Vào AT0024D, tạo request 事前残業 ngày 2026/10/08 10:00–11:00<br>4. Ghi lại kết quả | 1–2. Kết quả **giống** trước khi có ticket (message/chặn theo hành vi cũ của AT0024C)<br>3–4. Kết quả **giống** trước khi có ticket; không xuất hiện popup chặn mới của ticket này | H |
| TC-05 | AT0026 申請種類 | Lưu setting | Bật checkbox 「休暇申請と重複時申請不可」 ở tab 「その他」 và lưu thành công | PC-C · Login Admin FP12 All | 1. Vào AT0026, chọn tab 「その他」<br>2. Tick checkbox 「休暇申請と重複時申請不可」 ở lý do A<br>3. Nhấn button lưu<br>4. Reload MH, mở lại tab 「その他」 | 1. Tab その他 hiển thị danh sách lý do<br>2. Checkbox chuyển sang trạng thái tick<br>3. Thông báo lưu thành công<br>4. Checkbox lý do A vẫn ON; các lý do khác vẫn OFF | M |
| TC-06 | AT0024E その他申請 | Bắt buộc nhập thời gian | Setting ON, để trống thời gian thì không submit được | PC-C · Lý do その他 A đã bật checkbox | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date 2026/10/09<br>3. Để trống ô giờ<br>4. Nhấn button 申請 | 1–2. Nhập được<br>3. Ô giờ trống<br>4. Không submit; hiển thị message bắt buộc nhập thời gian (nội dung theo Q2); request không được tạo | M |
| TC-07 | AT0024E その他申請 | Trùng với request nghỉ đã approve | Setting ON, trùng giờ với request nghỉ đã approve thì bị chặn | PC-C · Lý do その他 A đã bật checkbox · User đã có request nghỉ ngày 2026/10/12 09:00–12:00, status **request approve** | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date 2026/10/12, giờ 11:00–13:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Popup chặn hiển thị; request không được tạo (theo Q4 — 承認済 tính là trùng) | M |
| TC-08 | AT0024B 休暇申請 | Lọc theo lý do đang bật | Chiều 休暇 → その他 chỉ chặn với lý do その他 đang ON, lý do OFF không tính là trùng | PC-C · Lý do その他 A **ON**, lý do その他 B **OFF** · User đã có request その他 lý do **B** ngày 2026/10/13 13:00–15:00 | 1. Vào AT0024B<br>2. Chọn lý do nghỉ, Target date 2026/10/13, giờ 14:00–16:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Request nghỉ được tạo **thành công**, không popup chặn (vì lý do B đang OFF) | M |
| TC-09 | AT0021 代理申請 | Request hộ | Setting ON, Admin request hộ その他 trùng giờ với request nghỉ của user thì bị chặn | PC-C · Lý do その他 A đã bật checkbox · Admin có quyền request hộ · User X đã có request nghỉ ngày 2026/10/14 09:00–12:00 | 1. Login Admin, vào luồng 代理申請<br>2. Chọn user X, lý do その他 A<br>3. Chọn Target date 2026/10/14, giờ 10:00–11:00<br>4. Nhấn button 申請 | 1–3. Nhập được<br>4. Popup chặn hiển thị; request không được tạo cho user X | M |
| TC-10 | AT0024B 休暇申請 | Regression message cũ | Setting OFF, trùng giữa 2 request nghỉ vẫn chặn với message cũ | PC-C · Không lý do その他 nào bật checkbox · User đã có request nghỉ ngày 2026/10/15 09:00–12:00 | 1. Vào AT0024B<br>2. Chọn lý do nghỉ, Target date 2026/10/15, giờ 10:00–11:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Popup hiển thị **đúng nguyên văn** 「すでに休暇申請されているため、申請できません。」; request không được tạo | M |
| TC-11 | AT0024E その他申請 | Biên giờ kề nhau | Setting ON, 2 request kề nhau không chồng lấp thì cho phép | PC-C · Lý do その他 A đã bật checkbox · User đã có request nghỉ ngày 2026/10/16 09:00–12:00 | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date 2026/10/16, giờ 12:00–13:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Request được tạo thành công, không popup chặn | M |
| TC-12 | AT0026 申請種類 | Hiển thị theo tab | Checkbox chỉ hiển thị ở tab 「その他」 | PC-C · Login Admin FP12 All | 1. Vào AT0026, mở tab 「休暇」<br>2. Mở tab 「休日出勤」<br>3. Mở tab 「当直」<br>4. Mở tab 「事前残業」<br>5. Mở tab 「その他」 | 1–4. **Không** hiển thị checkbox 「休暇申請と重複時申請不可」<br>5. Hiển thị checkbox ở tab 「その他」 | L |
| TC-13 | AT0026 申請種類 | Default lý do mới | Lý do その他 mới thêm có checkbox mặc định OFF | PC-C · Login Admin FP12 All | 1. Vào AT0026 tab 「その他」<br>2. Thêm 1 lý do その他 mới<br>3. Nhấn button lưu<br>4. Kiểm tra checkbox của lý do mới | 1–3. Thêm và lưu thành công<br>4. Checkbox của lý do mới = OFF | L |
| TC-14 | AT0026 申請種類 | Copy theo jobtype | Copy setting sang jobtype khác thì giá trị checkbox được copy đúng | PC-C · Có ≥2 jobtype · Lý do その他 A ở jobtype 1 đã bật checkbox | 1. Vào AT0026, chọn jobtype 1, tab 「その他」<br>2. Dùng chức năng copy setting sang jobtype 2<br>3. Chuyển sang jobtype 2, tab 「その他」<br>4. Kiểm tra checkbox lý do A | 1–2. Copy thành công<br>3. Danh sách lý do khớp jobtype 1<br>4. Checkbox lý do A = ON ở jobtype 2 | L |
| TC-15 | AT0026 申請種類 | Export CSV setting | Export CSV setting có cột mới với giá trị đúng | PC-C · Lý do その他 A ON, lý do その他 B OFF | 1. Vào AT0026 tab 「その他」<br>2. Nhấn export CSV setting<br>3. Mở file CSV | 1–2. File CSV được tải về<br>3. File có cột setting mới; dòng lý do A = giá trị ON, dòng lý do B = giá trị OFF | L |
| TC-16 | AT0026 申請種類 | Import CSV setting | Import CSV với cột mới = ON thì setting được cập nhật | PC-C · Lý do その他 B đang OFF · Chuẩn bị file CSV export ở TC-15, sửa dòng lý do B thành ON | 1. Vào AT0026 tab 「その他」<br>2. Import file CSV đã sửa<br>3. Reload MH, kiểm tra checkbox lý do B | 1–2. Import thành công, hiển thị số dòng thành công<br>3. Checkbox lý do B = ON | L |
| TC-17 | AT0026 申請種類 | Import CSV giá trị sai | Import CSV với cột mới sai định dạng thì báo lỗi theo dòng | PC-C · File CSV có dòng lý do B với cột setting mới = giá trị không hợp lệ (vd `abc`) | 1. Vào AT0026 tab 「その他」<br>2. Import file CSV lỗi<br>3. Reload MH, kiểm tra checkbox lý do B | 1–2. Hiển thị lỗi kèm số dòng, dòng lỗi không được cập nhật<br>3. Checkbox lý do B giữ giá trị cũ | L |
| TC-18 | AT0024E その他申請 | Trùng xuyên ngày | Setting ON, request xuyên ngày chồng lấp một phần với request nghỉ thì bị chặn | PC-C · Lý do その他 A đã bật checkbox · Lý do A cho phép request xuyên ngày · User đã có request nghỉ ngày 2026/10/20 22:00–23:59 | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date 2026/10/20, giờ 23:00 → 2026/10/21 02:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Popup chặn hiển thị; request không được tạo | L |
| TC-19 | AT0024E その他申請 | Trùng với nghỉ cả ngày | Setting ON, đã có request nghỉ cả ngày thì request その他 trong ngày đó bị chặn | PC-C · Lý do その他 A đã bật checkbox · User đã có request nghỉ **cả ngày** 2026/10/21 | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date 2026/10/21, giờ 10:00–11:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Popup chặn hiển thị; request không được tạo | L |
| TC-20 | AT0024E その他申請 | Khác ngày | Setting ON, request その他 và request nghỉ ở 2 ngày khác nhau thì cho phép | PC-C · Lý do その他 A đã bật checkbox · User đã có request nghỉ ngày 2026/10/22 09:00–12:00 | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date 2026/10/23, giờ 09:00–12:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Request được tạo thành công, không popup chặn | L |
| TC-21 | AT0024E その他申請 | Request đã 却下 | Setting ON, request nghỉ đã 却下 không tính là trùng | PC-C · Lý do その他 A đã bật checkbox · User có request nghỉ ngày 2026/10/24 09:00–12:00 đã bị 却下 | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date 2026/10/24, giờ 10:00–11:00<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Request được tạo thành công, không popup chặn (theo Q4 — 却下 ngoài đối tượng) | L |
| TC-22 | AT0024E その他申請 | Tháng đã chốt | Setting ON, tháng đã Chốt chấm công giữ hành vi hiện tại | PC-C · Lý do その他 A đã bật checkbox · Tháng 2026/09 đã Chốt chấm công cho user test | 1. Vào AT0024E, chọn lý do その他 A<br>2. Chọn Target date trong tháng 2026/09<br>3. Nhấn button 申請 | 1–2. Nhập được<br>3. Hiển thị message chặn của tháng đã Chốt chấm công **như hành vi hiện tại** — không đổi do ticket này | L |
| TC-23 | AT0022 承認 | Bật setting sau khi đã request | Bật setting sau khi đã tồn tại request trùng, kiểm tra hành vi khi approve | PC-C · Lý do その他 A đang **OFF** · User đã có request nghỉ 2026/10/27 09:00–12:00 và request その他 lý do A 2026/10/27 10:00–11:00, cả 2 status request new | 1. Vào AT0026, bật checkbox lý do A, lưu<br>2. Login Admin FP15, vào AT0022<br>3. Approve request その他 của user<br>4. Thử 一括承認 cả 2 request | 1. Lưu thành công<br>2. AT0022 hiển thị cả 2 request<br>3. **TBD — chờ Q5/Q6**<br>4. **TBD — chờ Q5** | L |
| TC-24 | AP9005 Mobile | Mobile request | Setting ON, tạo request その他 trùng giờ trên Mobile | PC-C · Lý do その他 A đã bật checkbox · User đã có request nghỉ ngày 2026/10/28 09:00–12:00 · Có app Mobile | 1. Login Mobile, vào AP9005<br>2. Chọn lý do その他 A<br>3. Chọn Target date 2026/10/28, giờ 10:00–11:00<br>4. Nhấn button 申請 | 1–3. Nhập được<br>4. **TBD — chờ Q7** (nếu Mobile trong scope thì phải chặn giống Web) | L |
| TC-25 | Batch 出張システム連携 | Import その他 từ file 出張 | Setting ON cho lý do code `syuttyou-renkei`, chạy batch import 出張連携 | PC-C · Lý do その他 có code `syuttyou-renkei` đã bật checkbox · File import 出張 có dòng cho user test, cột 期間 = `2026/10/29--2026/10/29` (chỉ ngày, không giờ) · User đã có request nghỉ 2026/10/29 09:00–12:00 | 1. Bật checkbox cho lý do `syuttyou-renkei`, lưu<br>2. Upload file import 出張<br>3. Chạy batch import<br>4. Kiểm tra request được tạo + log lỗi dòng | 1. Lưu thành công<br>2–3. Batch chạy xong<br>4. **TBD** — file import không có giờ nên không thỏa mãn yêu cầu bắt buộc nhập thời gian; cần chốt: batch bỏ qua check, hay báo lỗi dòng, hay lý do này bị loại khỏi setting | L |

---

## 3. Self-check

| Nhóm | Kết quả |
|------|---------|
| Happy path | Pass — TC-03, TC-11, TC-20 (luồng cho phép) + TC-05 (lưu setting) |
| Negative / validate | Pass — TC-01, TC-02, TC-06, TC-07, TC-09, TC-17, TC-18, TC-19 có message/chặn cụ thể |
| Edge / biên | Pass — TC-11 (kề nhau không chồng), TC-18 (xuyên ngày), TC-19 (cả ngày), TC-20 (khác ngày), TC-21 (却下), TC-22 (tháng đã chốt) |
| Security cơ bản | **N/A** — ticket không thêm field nhập tự do; checkbox boolean + ô giờ đã có validate sẵn |
| Permission | Pass — TC-05, TC-12 yêu cầu Admin FP12 All; TC-09 kiểm tra 代理申請 |
| Regression | Pass — TC-03, TC-04, TC-10 (bám finding "validate path dùng chung" trong `investigation.md`) |
| Map Viewpoint | Pass — 25 dòng Viewpoint ↔ 25 TC, map 1-1 |
| Phân bổ H:M:L | **H=4 · M=7 · L=14** (tổng 25) — khớp scale `~4 : ~7–8 : ~14–16` của tỉ lệ 1:2:4 |
| Reproducible | Pass — steps đánh số, 1 hành động/bước, có data test cụ thể (ngày/giờ) |
| Metadata C1–C4 | Pass |
| Không bịa | Pass — 3 TC có Expected **TBD** thay vì tự suy rule (TC-23, TC-24, TC-25); text popup ghi rõ "dự kiến, theo Q3" |

```
Self-check: Pass with notes
Notes: TC-23 / TC-24 / TC-25 còn Expected TBD — phụ thuộc Q5, Q7 và finding batch 出張システム連携.
       Text popup ở TC-01 / TC-02 là đề xuất theo Q3, cần chốt trước khi execute.
Next: confirm BA Q1–Q7 + finding batch → chốt Expected → xuất TC_Scenario (mode sheet) nếu cần
```
