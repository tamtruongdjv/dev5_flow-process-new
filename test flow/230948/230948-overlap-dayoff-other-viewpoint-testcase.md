# Viewpoint & Test Case — #230948 Overlap 休暇申請 ↔ その他申請

| Mục | Nội dung |
|-----|----------|
| Ticket | #230948 |
| Nguồn | `requirements.md`, `230948-overlap-dayoff-other-implementation-plan.md`, `230948-overlap-dayoff-other-impact-investigation.md`, `230948-overlap-dayoff-other-req-verification.md`, `230948-overlap-dayoff-other-test-matrix.md` |
| Màn hình | AT0026 (setting), AT0024 (submit web), AT0022 (approve), AP9005 (submit mobile) |
| Skill | `viet-viewpoint-testcase` — mode `viewpoint` → `tc` |

**Scope in:** checkbox `休暇申請と重複時申請不可` per lý do (`申請項目`) trong option その他 tại AT0026 (theo tháng); bắt buộc nhập giờ khi flag ON; chặn overlap 2 chiều giữa その他 (flag ON) và 休暇 khi tạo (AT0024/AP9005) và khi approve (AT0022); áp dụng cho new (`申請中`) + approved (`承認済`); 終日休/半日休 lấy giờ plan; dải ngày check theo từng ngày; áp dụng mọi bệnh viện.

**Scope out:** overlap với 残業/研鑽/当直/休日出勤/事前残業; FE chi tiết UI popup (đã handle ở dev khác); batch/shift/calendar (không có caller).

---

## 1. Viewpoint

| Input | Output | Priority |
|-------|--------|----------|
| AT0026 — bật checkbox `休暇申請と重複時申請不可` cho 1 lý do その他 (vd 出張) của tháng đang chỉnh, Save | Checkbox lưu ON cho đúng lý do + đúng tháng đó; các lý do khác trong その他 không đổi | H |
| AT0026 — tắt checkbox đã bật, Save | Checkbox lưu OFF; request その他 lý do đó không còn bị check overlap/bắt buộc giờ | M |
| AT0026 — lý do mới / tháng chưa từng setting | Checkbox mặc định OFF | M |
| AT0026 — bật checkbox ở tháng N, tháng N+1 giữ nguyên chưa chỉnh | Setting tháng N+1 không bị ảnh hưởng bởi thay đổi ở tháng N | M |
| AT0026 — bật checkbox cho lý do A, lý do B (khác) trong その他 không đổi | Chỉ lý do A bị áp flag; request lý do B không bị bắt buộc giờ/không check overlap | M |
| AT0024/AP9005 — tạo その他 lý do có flag ON, để trống Start/End | Chặn gửi, hiển thị error bắt buộc nhập giờ (message tương ứng AT0024_E063) | H |
| AT0024/AP9005 — tạo その他 lý do có flag ON, nhập giờ hợp lệ, không trùng 休暇 nào | Gửi thành công | H |
| AT0024/AP9005 — tạo その他 lý do flag ON, giờ trùng 休暇 (`申請中`) đã có của chính user | Chặn gửi; message: `指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。` | H |
| AT0024/AP9005 — tạo その他 lý do flag ON, giờ trùng 休暇 (`承認済`) đã có của chính user | Chặn gửi; cùng message như trên | H |
| AT0024/AP9005 — tạo その他 lý do flag OFF, giờ trùng 休暇 đã có | Gửi thành công (giữ hành vi cũ, không check overlap) | M |
| AT0024/AP9005 — tạo その他 lý do flag ON đồng thời bật `代償休息` | Vẫn bắt buộc nhập giờ (không phụ thuộc `代償休息` như logic cũ) | M |
| AT0024/AP9005 — tạo 休暇 trùng その他 (flag ON, `申請中`) đã có | Chặn gửi; message: `指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。` | H |
| AT0024/AP9005 — tạo 休暇 trùng その他 (flag ON, `承認済`) đã có | Chặn gửi; cùng message như trên | H |
| AT0024/AP9005 — tạo 休暇 trùng その他 nhưng lý do đó flag OFF | Gửi thành công (không chặn) | M |
| AT0024/AP9005 — tạo 休暇 dạng `終日休`/`半日休` (không có giờ cụ thể) trùng khung giờ plan (`勤務予定`/`所定時間`) với その他 (flag ON) đã có | Chặn gửi (hệ thống lấy giờ plan của ngày đó làm giờ 休暇 để so sánh) | H |
| AT0024/AP9005 — tạo 休暇 `終日休`/`半日休` nhưng giờ plan không trùng その他 (flag ON) | Gửi thành công | M |
| AT0024/AP9005 — tạo その他/休暇 dải ngày (`期間で指定`), chỉ 1 vài ngày trong dải trùng giờ với request kia | Chỉ chặn nếu có ít nhất 1 ngày trong dải trùng; message nêu rõ theo case | H |
| AT0024/AP9005 — その他 gửi trước, 休暇 gửi sau bị trùng giờ | 休暇 (gửi sau) bị chặn — không phân biệt loại nào gửi trước | M |
| AT0024/AP9005 — 休暇 gửi trước, その他 gửi sau bị trùng giờ | その他 (gửi sau) bị chặn | M |
| AT0024/AP9005 — その他 flag ON, giờ liền kề (endその他 = start休暇, không overlap thực) | Không bị chặn (boundary — không tính là trùng) | M |
| AT0024/AP9005 — その他 flag ON, giờ overlap một phần (partial overlap) với 休暇 | Chặn gửi | H |
| Regression AT0024 — 休暇 trùng 休暇 khác (leave-leave, không liên quan その他) | Hành vi giữ nguyên như cũ, chặn với `AT0024_E003` | H |
| AT0022 — Admin approve その他 (flag ON) đang trùng giờ với 休暇 hiện có (new/approved) | Chặn approve; hiển thị message lỗi tương ứng | H |
| AT0022 — Admin approve 休暇 đang trùng giờ với その他 (flag ON) hiện có (new/approved) | Chặn approve; hiển thị message lỗi tương ứng | H |
| AT0022 — approve request その他/休暇 đã tồn tại **trước khi** Admin bật checkbox ở AT0026, nay đang trùng giờ | Vẫn bị chặn approve (áp dụng cả request tạo trước khi bật flag) | H |
| AT0022 — approve khi lý do その他 flag OFF, dù trùng giờ với 休暇 | Approve thành công, không chặn | M |
| AT0022 — approve batch nhiều request cùng lúc, chỉ 1 request trong batch bị overlap | Chỉ request overlap bị chặn/báo lỗi; request khác không bị ảnh hưởng | M |
| Regression AT0022 — approve 休暇 trùng 休暇 khác (leave-leave) | Hành vi giữ nguyên, chặn với `AT0022_E016` | H |
| AT0026 — export CSV setting その他 sau khi bật checkbox | Cột `休暇申請と重複時申請不可` = giá trị tương ứng ON theo spec | M |
| AT0026 — import CSV cột checkbox = giá trị ON/OFF hợp lệ | Setting cập nhật khớp giá trị import | M |
| AT0026 — import CSV cột checkbox giá trị không hợp lệ / thiếu cột | Không áp sai giá trị; error hoặc giữ nguyên setting cũ theo spec, không crash | L |
| Nhiều bệnh viện — bật checkbox ở bệnh viện A | Bệnh viện B không bị ảnh hưởng (setting theo từng bệnh viện) | M |
| AT0024/AP9005 — その他 flag ON, nhập Start > End (giờ không hợp lệ) | Error validate định dạng giờ (không liên quan riêng ticket này nhưng phải không crash/behave đúng) | L |
| AT0024/AP9005 — その他 flag ON, check overlap với 休暇 của **user khác** (không phải chính mình) | Không bị chặn (chỉ so sánh trong phạm vi request của cùng 1 user) | M |
| Mobile AP9005 — hành vi đồng nhất với AT0024 cho toàn bộ case trên (require time / overlap 2 chiều / new+approved / 終日休/半日休 / dải ngày) | Kết quả giống hệt AT0024 tương ứng | H |

```
Mode: viewpoint → tc
Sẵn sàng viết TC: Có
Viewpoint coverage: 34 dòng / AT0026, AT0024, AT0022, AP9005
TC ước tính: ~48 case (map 1:1 ~ 1:1.5 từ Viewpoint, có tách thêm positive/negative)
```

---

## 2. Test Case

### Metadata đầu file (map Sheet C1–C4)

| Field | Value |
|-------|-------|
| Module (C1) | Attendance |
| Screen (C2) | AT0026, AT0024, AT0022 |
| Creator (C3) | `{{creator_display}}` *(People chip trên Sheet — điền khi import Sheet)* |
| Screen (C4) | AP9005 |

**Precondition chung:**
- User có tài khoản nhân viên (submit request) và tài khoản Admin (approve) trên cùng bệnh viện test.
- AT0026 đã mở option `その他`, có sẵn lý do test (vd `出張`) với checkbox `休暇申請と重複時申請不可` — trạng thái theo từng TC.
- User có sẵn ít nhất 1 request `休暇` và 1 request `その他` mẫu để tạo tình huống trùng/không trùng khi cần (tạo trong bước Preconditions riêng của từng TC nếu không dùng chung).

---

### H (13 case) — chạy Jackfruit + Dev + Stg

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |
|-----|----------|--------------|-----------------|---------------|------------|-----------------|----------|
| 1 | AT0026 | Config checkbox | Bật checkbox cho 1 lý do, Save | Precondition chung; checkbox đang OFF | 1. Mở AT0026 → option その他 → lý do `出張` 2. Mở popup 説明 (icon bút) 3. Bật checkbox `休暇申請と重複時申請不可` 4. Save | 1. Checkbox giữ ON sau khi mở lại 2. Chỉ áp dụng cho lý do `出張` của tháng đang chỉnh, lý do khác/tháng khác không đổi | H |
| 2 | AT0024 | その他 submit | その他 flag ON — thiếu giờ Start/End bị chặn | Lý do `出張` flag ON (TC1) | 1. Mở AT0024, chọn その他 → lý do `出張` 2. Không nhập Start/End 3. Nhấn gửi | Chặn gửi; hiển thị error bắt buộc nhập giờ (message AT0024_E063) | H |
| 3 | AT0024 | その他 submit | その他 flag ON, giờ hợp lệ, không trùng 休暇 → thành công | Lý do `出張` flag ON; user chưa có 休暇 trùng giờ | 1. Mở AT0024, chọn その他 → lý do `出張` 2. Nhập Start=09:00, End=10:00 (ngày X) 3. Gửi | Gửi thành công; request その他 ở trạng thái 申請中 | H |
| 4 | AT0024 | その他 vs 休暇 (新規) | その他 flag ON trùng giờ 休暇 申請中 → chặn | Lý do flag ON; user đã có 休暇 09:00–11:00 ngày X, trạng thái 申請中 | 1. Mở AT0024, chọn その他 → lý do `出張` 2. Nhập Start=09:30, End=10:30 ngày X 3. Gửi | Chặn gửi; message: `指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。` | H |
| 5 | AT0024 | その他 vs 休暇 (承認済) | その他 flag ON trùng giờ 休暇 đã 承認済 → chặn | Lý do flag ON; user đã có 休暇 09:00–11:00 ngày X, trạng thái 承認済 | 1. Mở AT0024, chọn その他 → lý do `出張` 2. Nhập Start=09:30, End=10:30 ngày X 3. Gửi | Chặn gửi; cùng message như TC4 | H |
| 6 | AT0024 | 休暇 vs その他 (新規) | 休暇 trùng その他 flag ON 申請中 → chặn | Lý do flag ON; user đã có その他 (lý do `出張`) 09:00–10:00 ngày X, 申請中 | 1. Mở AT0024, chọn 休暇 2. Nhập Start=09:30, End=10:30 ngày X 3. Gửi | Chặn gửi; message: `指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。` | H |
| 7 | AT0024 | 休暇 vs その他 (承認済) | 休暇 trùng その他 flag ON đã 承認済 → chặn | Lý do flag ON; その他 09:00–10:00 ngày X đã 承認済 | 1. Mở AT0024, chọn 休暇 2. Nhập Start=09:30, End=10:30 ngày X 3. Gửi | Chặn gửi; cùng message như TC6 | H |
| 8 | AT0024 | 休暇 終日休/半日休 vs その他 | 休暇 終日休 (lấy giờ plan) trùng その他 flag ON → chặn | Lý do flag ON; ngày X có 勤務予定 09:00–18:00; その他 09:00–10:00 ngày X đã tồn tại | 1. Mở AT0024, chọn 休暇 → loại 終日休, ngày X (không nhập giờ) 2. Gửi | Hệ thống lấy giờ plan 09:00–18:00 làm giờ 休暇 để so sánh; overlap với その他 → chặn gửi, đúng message | H |
| 9 | AT0024 | Dải ngày (期間で指定) | Request dải ngày — chỉ ngày trùng bị chặn | Lý do flag ON; その他 09:00–10:00 ngày giữa dải (vd ngày X+1) đã tồn tại | 1. Mở AT0024, chọn 休暇 → `期間で指定` từ ngày X đến X+2, giờ mỗi ngày 09:30–10:30 2. Gửi | Chặn gửi do ngày X+1 trong dải trùng giờ với その他; message nêu đúng ngày/loại trùng theo spec | H |
| 10 | AT0024 | Overlap một phần | その他 flag ON overlap một phần với 休暇 (không trùng toàn bộ) → vẫn chặn | Lý do flag ON; 休暇 09:00–11:00 ngày X đã tồn tại | 1. Mở AT0024, その他 lý do `出張` 2. Nhập Start=10:30, End=12:00 ngày X (chỉ overlap 30 phút cuối) 3. Gửi | Chặn gửi vì có phần overlap; đúng message | H |
| 11 | AT0024 | Regression leave-leave | 休暇 trùng 休暇 khác — hành vi cũ giữ nguyên | User đã có 休暇 khác 09:00–10:00 ngày X, 申請中 | 1. Mở AT0024, chọn 休暇 2. Nhập Start=09:30, End=10:30 ngày X 3. Gửi | Chặn gửi với message/mã lỗi `AT0024_E003` như hành vi cũ (không đổi) | H |
| 12 | AT0022 | Approve その他 vs 休暇 | Approve その他 flag ON đang trùng 休暇 → chặn | その他 (flag ON) và 休暇 cùng user trùng giờ, cả 2 đang 申請中 (tạo bằng cách bypass hoặc data seed nếu create đã chặn — theo hướng dẫn tester môi trường) | 1. Đăng nhập Admin, mở AT0022 2. Chọn approve request その他 đang trùng giờ 休暇 3. Xác nhận approve | Chặn approve; hiển thị message lỗi tương ứng overlap cross-type | H |
| 13 | AT0022 | Approve request tạo trước khi bật flag | Approve request cũ (tạo trước khi bật checkbox) vẫn bị chặn nếu trùng giờ | Request その他 tạo khi flag còn OFF, sau đó Admin bật flag ở AT0026, request vẫn 申請中 và trùng giờ với 休暇 hiện có | 1. Xác nhận flag đang ON tại AT0026 2. Mở AT0022, approve request その他 tạo trước đó 3. Xác nhận | Chặn approve dù request được tạo trước khi bật flag; message lỗi tương ứng | H |

### M (17 case) — chạy Jackfruit + Dev; Skip Stg

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |
|-----|----------|--------------|-----------------|---------------|------------|-----------------|----------|
| 14 | AT0026 | Config checkbox | Tắt checkbox đã bật, Save | Lý do `出張` đang flag ON | 1. Mở AT0026 → lý do `出張` → popup 説明 2. Tắt checkbox 3. Save | Checkbox lưu OFF; request その他 lý do này không còn bị bắt buộc giờ/overlap check | M |
| 15 | AT0026 | Config checkbox | Lý do mới / tháng chưa setting → mặc định OFF | Lý do hoặc tháng chưa từng chỉnh checkbox này | 1. Mở AT0026, lý do/tháng mới 2. Mở popup 説明 | Checkbox mặc định OFF | M |
| 16 | AT0026 | Config theo tháng | Setting tháng N không ảnh hưởng tháng N+1 | Checkbox tháng N đang OFF, tháng N+1 chưa chỉnh | 1. Bật checkbox tháng N, Save 2. Chuyển sang xem tháng N+1 | Setting tháng N+1 vẫn giữ trạng thái cũ (không đổi theo tháng N) | M |
| 17 | AT0026 | Config theo lý do | Bật checkbox lý do A, lý do B khác không đổi | 2 lý do その他: A (`出張`), B (`学会`), cả 2 đang OFF | 1. Bật checkbox cho lý do A, Save 2. Kiểm tra popup 説明 của lý do B | Lý do A = ON; lý do B vẫn OFF | M |
| 18 | AT0024 | その他 submit | その他 flag OFF, trùng giờ 休暇 → vẫn gửi thành công | Lý do `出張` flag OFF; user có 休暇 09:00–10:00 ngày X | 1. Mở AT0024, その他 lý do `出張` 2. Nhập Start=09:30, End=10:00 ngày X 3. Gửi | Gửi thành công (giữ hành vi cũ, không check overlap khi flag OFF) | M |
| 19 | AT0024 | その他 + 代償休息 | その他 flag ON kèm bật 代償休息 vẫn bắt buộc giờ | Lý do có cả flag `休暇申請と重複時申請不可` ON và `代償休息` ON | 1. Mở AT0024, その他 lý do này 2. Không nhập giờ 3. Gửi | Chặn gửi, bắt buộc nhập giờ (không phụ thuộc trạng thái `代償休息`) | M |
| 20 | AT0024 | 休暇 vs その他 flag OFF | 休暇 trùng その他 nhưng lý do đó flag OFF → gửi thành công | その他 (flag OFF) 09:00–10:00 ngày X đã tồn tại | 1. Mở AT0024, chọn 休暇 2. Nhập Start=09:30, End=10:30 ngày X 3. Gửi | Gửi thành công, không chặn | M |
| 21 | AT0024 | 休暇 終日休/半日休 | 休暇 終日休/半日休 không trùng giờ plan với その他 → thành công | Lý do flag ON; その他 18:30–19:00 ngày X (ngoài giờ plan 09:00–18:00) | 1. Mở AT0024, chọn 休暇 → 終日休 ngày X 2. Gửi | Gửi thành công vì giờ plan không overlap その他 | M |
| 22 | AT0024 | Thứ tự gửi | その他 gửi trước, 休暇 gửi sau trùng giờ → 休暇 (gửi sau) bị chặn | Lý do flag ON; その他 đã gửi 09:00–10:00 ngày X trước | 1. Gửi その他 09:00–10:00 ngày X trước (thành công) 2. Gửi tiếp 休暇 09:30–10:30 ngày X | 休暇 (request gửi sau) bị chặn; message tương ứng | M |
| 23 | AT0024 | Thứ tự gửi | 休暇 gửi trước, その他 gửi sau trùng giờ → その他 (gửi sau) bị chặn | Lý do flag ON; 休暇 đã gửi 09:00–10:00 ngày X trước | 1. Gửi 休暇 09:00–10:00 ngày X trước (thành công) 2. Gửi tiếp その他 09:30–10:30 ngày X | その他 (gửi sau) bị chặn; message tương ứng | M |
| 24 | AT0024 | Boundary giờ | Giờ liền kề (end = start, không overlap thực) → không chặn | Lý do flag ON; 休暇 09:00–10:00 ngày X đã tồn tại | 1. Mở AT0024, その他 lý do flag ON 2. Nhập Start=10:00, End=11:00 ngày X (liền kề, không chồng lấn) 3. Gửi | Gửi thành công, không bị coi là overlap | M |
| 25 | AT0022 | Approve flag OFF | Approve khi lý do flag OFF, dù trùng giờ → thành công | その他 lý do flag OFF, trùng giờ 休暇 hiện có | 1. Mở AT0022, chọn approve request その他 này 2. Xác nhận | Approve thành công, không bị chặn | M |
| 26 | AT0022 | Approve batch | Approve batch nhiều request, chỉ 1 request overlap | Batch gồm ≥2 request その他/休暇, chỉ 1 cặp bị trùng giờ (flag ON) | 1. Mở AT0022, chọn nhiều request để approve cùng lúc (bao gồm request overlap) 2. Xác nhận approve batch | Chỉ request overlap bị chặn/hiển thị lỗi; các request khác approve thành công bình thường | M |
| 27 | AT0026 | CSV export | Export CSV — cột checkbox = ON | Lý do `出張` flag ON đã Save | 1. Export CSV setting その他 2. Mở file, kiểm tra cột `休暇申請と重複時申請不可` | Cột tương ứng = giá trị ON theo spec (vd `あり`) | M |
| 28 | AT0026 | CSV import | Import CSV cột checkbox = ON/OFF hợp lệ | File CSV có cột checkbox hợp lệ | 1. Import file 2. Mở lại AT0026 kiểm tra popup 説明 | Checkbox khớp giá trị import | M |
| 29 | Multi-hospital | Config độc lập | Bật checkbox bệnh viện A không ảnh hưởng bệnh viện B | 2 tài khoản Admin ở 2 bệnh viện khác nhau, cùng có lý do `出張` | 1. Bệnh viện A: bật checkbox lý do `出張`, Save 2. Bệnh viện B: mở AT0026 kiểm tra lý do `出張` | Bệnh viện B vẫn giữ trạng thái checkbox cũ (không bị ảnh hưởng bởi thay đổi ở A) | M |
| 30 | AT0024 | Phạm vi user | その他 flag ON overlap với 休暇 của user khác → không bị chặn | User B có 休暇 09:00–10:00 ngày X; User A đang tạo その他 flag ON cùng giờ | 1. Đăng nhập User A, mở AT0024, その他 lý do flag ON 2. Nhập Start=09:00, End=10:00 ngày X 3. Gửi | Gửi thành công (chỉ so sánh overlap trong phạm vi request của cùng 1 user) | M |

### L (18 case) — chỉ Jackfruit; Skip Dev & Stg

| No. | Features | Sub Features | Test Case Title | Preconditions | Test Steps | Expected Result | Priority |
|-----|----------|--------------|-----------------|---------------|------------|-----------------|----------|
| 31 | AT0026 | CSV import invalid | Import CSV cột checkbox giá trị không hợp lệ | File CSV cột checkbox = giá trị lạ (vd `xyz`) hoặc thiếu cột | 1. Import file | Không áp sai giá trị vào setting hiện tại; error theo spec hoặc giữ nguyên setting cũ; không crash | L |
| 32 | AT0024 | Validate giờ | その他 flag ON nhập Start > End | Lý do flag ON | 1. Mở AT0024, その他 lý do này 2. Nhập Start=11:00, End=09:00 ngày X 3. Gửi | Error validate định dạng giờ không hợp lệ; không gửi, không crash | L |
| 33 | AP9005 | その他 submit (Mobile) | Mobile — その他 flag ON thiếu giờ → chặn | Lý do flag ON (đồng bộ setting AT0026) | 1. Mở app mobile AP9005, chọn その他 lý do này 2. Không nhập Start/End 3. Gửi | Chặn gửi; error bắt buộc nhập giờ giống AT0024 | L |
| 34 | AP9005 | その他 submit (Mobile) | Mobile — その他 flag ON, giờ hợp lệ không trùng → thành công | Lý do flag ON; không có 休暇 trùng giờ | 1. Mở app mobile, その他 lý do này 2. Nhập giờ hợp lệ không trùng 3. Gửi | Gửi thành công | L |
| 35 | AP9005 | その他 vs 休暇 (Mobile) | Mobile — その他 flag ON trùng 休暇 申請中 → chặn | Lý do flag ON; user có 休暇 申請中 trùng giờ | 1. Mở app mobile, その他 lý do này, nhập giờ trùng 休暇 2. Gửi | Chặn gửi; message giống AT0024 | L |
| 36 | AP9005 | その他 vs 休暇 (Mobile) | Mobile — その他 flag ON trùng 休暇 承認済 → chặn | Lý do flag ON; user có 休暇 承認済 trùng giờ | 1. Mở app mobile, その他 lý do này, nhập giờ trùng 休暇 2. Gửi | Chặn gửi; message giống AT0024 | L |
| 37 | AP9005 | 休暇 vs その他 (Mobile) | Mobile — 休暇 trùng その他 flag ON 申請中 → chặn | Lý do flag ON; user có その他 申請中 trùng giờ | 1. Mở app mobile, chọn 休暇, nhập giờ trùng その他 2. Gửi | Chặn gửi; message giống AT0024 | L |
| 38 | AP9005 | 休暇 vs その他 (Mobile) | Mobile — 休暇 trùng その他 flag ON 承認済 → chặn | Lý do flag ON; その他 承認済 trùng giờ | 1. Mở app mobile, chọn 休暇, nhập giờ trùng その他 2. Gửi | Chặn gửi; message giống AT0024 | L |
| 39 | AP9005 | 終日休/半日休 (Mobile) | Mobile — 休暇 終日休 lấy giờ plan trùng その他 flag ON → chặn | Lý do flag ON; その他 trùng giờ plan ngày X | 1. Mở app mobile, chọn 休暇 → 終日休 ngày X 2. Gửi | Chặn gửi (lấy giờ plan để so sánh), giống AT0024 | L |
| 40 | AP9005 | Dải ngày (Mobile) | Mobile — request dải ngày, chỉ ngày trùng bị chặn | Lý do flag ON; その他 trùng giờ 1 ngày trong dải | 1. Mở app mobile, chọn 休暇 `期間で指定` nhiều ngày 2. Gửi | Chặn do ngày trùng trong dải; hành vi giống AT0024 | L |
| 41 | AP9005 | Flag OFF (Mobile) | Mobile — その他 flag OFF trùng 休暇 → vẫn gửi thành công | Lý do flag OFF | 1. Mở app mobile, その他 lý do flag OFF, nhập giờ trùng 休暇 đã có 2. Gửi | Gửi thành công, không chặn | L |
| 42 | AT0022 | Regression | Approve 休暇 trùng 休暇 khác (leave-leave) — hành vi cũ giữ nguyên | 2 request 休暇 trùng giờ, không liên quan その他 | 1. Mở AT0022, approve request 休暇 đang trùng giờ 休暇 khác 2. Xác nhận | Chặn approve với mã lỗi `AT0022_E016` như hành vi cũ (không đổi) | L |
| 43 | AT0026 | Permission | User không có quyền Setting mở AT0026 | Account role thường (không phải Admin) | 1. Truy cập URL/màn AT0026 | Không truy cập được hoặc không sửa được checkbox, theo phân quyền hệ thống hiện có | L |
| 44 | AT0024 | Input phá hoại | Nhập ký tự đặc biệt / script vào field liên quan request (nếu có free-text) | Lý do その他 có field comment | 1. Mở AT0024, nhập `<script>alert(1)</script>` vào comment 2. Gửi | Không crash hệ thống; dữ liệu được escape/xử lý an toàn, không thực thi script | L |
| 45 | AT0026 | CSV export | Export CSV — cột checkbox = OFF | Lý do flag OFF đã Save | 1. Export CSV 2. Mở file kiểm tra cột | Cột `休暇申請と重複時申請不可` = giá trị OFF theo spec (vd `なし`) | L |
| 46 | AT0026 | CSV import rỗng | Import file CSV rỗng / thiếu cột checkbox | File CSV thiếu cột cấu hình mới | 1. Import file | Error rõ ràng hoặc giữ nguyên setting cũ theo spec; không crash | L |
| 47 | AT0024 | Chuỗi dài | Nhập comment rất dài (>5000 ký tự) khi gửi その他 flag ON | Lý do flag ON, đã nhập giờ hợp lệ | 1. Dán chuỗi >5000 ký tự vào comment 2. Gửi | Không crash; hệ thống cắt/reject theo giới hạn + message nếu có, không ảnh hưởng luồng overlap check | L |
| 48 | AT0022 | Header/hiển thị | Danh sách request tại AT0022 hiển thị đúng loại (その他/休暇) khi có overlap bị chặn | Có request bị chặn approve do overlap | 1. Mở AT0022, xem danh sách request bị lỗi overlap | Hiển thị đúng loại request, đúng message lỗi tương ứng theo từng loại (E chặn その他 khác E chặn 休暇) | L |

**Đếm Priority:** **H = 13 · M = 17 · L = 18** (tổng 48 TC) — xấp xỉ tỉ lệ mục tiêu 1:2:4 nhưng lệch nhẹ về phía H/M do ticket có nhiều nhánh business rule rủi ro cao (2 chiều overlap × 2 màn create/approve × mobile). Ghi note: có thể gộp bớt case L trùng lặp giữa AP9005/AT0024 nếu team muốn giảm khối lượng Jackfruit.

---

## 3. Coverage tóm tắt (RTM nhẹ)

| Viewpoint (nhóm) | REQ | No. TC |
|-------------------|-----|--------|
| AT0026 config checkbox (bật/tắt/mặc định/theo tháng/theo lý do) | REQ-1 | 1, 14, 15, 16, 17 |
| AT0024 その他 bắt buộc giờ khi flag ON | REQ-2 | 2, 19 |
| AT0024 その他 vs 休暇 (2 chiều, new+approved, thứ tự gửi, boundary, partial overlap) | REQ-2, REQ-3 | 3, 4, 5, 6, 7, 10, 18, 20, 22, 23, 24, 30 |
| 終日休/半日休 lấy giờ plan + dải ngày | REQ-2, REQ-3 | 8, 9, 21, 39, 40 |
| Regression leave-leave (create + approve) | — | 11, 42 |
| AT0022 approve overlap (2 chiều, request cũ trước khi bật flag, batch, flag OFF) | REQ-3 | 12, 13, 25, 26, 48 |
| CSV export/import (ON/OFF/invalid/rỗng) | REQ-1 | 27, 28, 31, 45, 46 |
| Multi-hospital độc lập | REQ-1 | 29 |
| AP9005 Mobile (đầy đủ nhánh tương ứng AT0024) | REQ-4 | 33–41 |
| Permission / input phá hoại / chuỗi dài | Non-functional | 43, 44, 47 |

---

## 4. Self-check

```
Self-check: Pass with notes
Fail / notes:
- H:M:L = 13:17:18 — lệch nhẹ so với tỉ lệ mục tiêu 1:2:4 (nghiêng H/M) vì ticket có nhiều nhánh
  business rule rủi ro cao (2 chiều × 2 màn × mobile); chấp nhận do risk cao, có thể hạ priority
  một số case AP9005 lặp logic xuống L nếu team muốn giảm khối lượng Dev/Stg.
- Message lỗi dùng đúng text spec cho create (AT0024). Message lỗi approve (AT0022) hiện chỉ có
  code AT0022_E045/E046 tùy version code — cần confirm với Dev text JP cuối cùng trước khi chốt
  Expected Result chính thức (xem req-verification.md: MSG_AT0022_E046 placeholder).
- Test T1/T2 (remark round-trip, CSV) trong test-matrix.md đang note "pending/gap" ở backend —
  TC 27/28/31/45/46 ở đây là test theo UI/luồng thực tế, độc lập với unit test backend.
Next: review với Dev/BA phần message AT0022 trước khi xuất Sheet chính thức.
```
