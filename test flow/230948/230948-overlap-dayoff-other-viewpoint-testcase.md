# Viewpoint & Test Case — #230948 Overlap 休暇申請 ↔ その他申請

```
Mode: viewpoint → tc
Skill: viet-viewpoint-testcase (theo màn → H/M/L; default + legacy)
```

| Mục | Nội dung |
|-----|----------|
| Ticket | #230948 |
| Nguồn | `requirements.md` + impact/plan/verification/test-matrix |
| Screen (C2) | AT0026, AT0024, AT0022 |
| Screen (C4) | AP9005, AP9007 |
| Thứ tự TC | **AT0026 → AT0024(その他→休暇) → AT0022(その他→休暇) → AP9005 → AP9007**; trong mỗi loại **H→M→L** |

**Scope in:** checkbox overlap (default OFF); create/approve 2 chiều; AP9005 parity AT0024 (self only); **AP9007 parity AT0022** (BE chung, FE mobile không sửa — vẫn test đủ).

**Scope out:** overlap 残業/研鑽/当直/…; FE popup chi tiết ngoài message/code; batch/shift/calendar; **request hộ người khác** (chỉ AT0024 — AP9005 không có).

**Message SSOT:**

| Case | Code | Message |
|------|------|---------|
| Chặn その他 (đã có 休暇) | `AT0024_E021` / approve `AT0022_E046` | `指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。` |
| Chặn 休暇 (đã có その他 flag ON) | `AT0024_E021` / `AT0022_E046` | `指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。` |
| Thiếu giờ | `AT0024_E063` | (message E063 hiện có) |
| Leave-leave create / approve | `AT0024_E003` / `AT0022_E016` | (giữ nguyên) |

**Ngày cố định:** `date=2026-10-01`. `reason=出張`, `reason_B=学会`.

---

## 1. Viewpoint (nhóm theo màn)

### AT0026

| # | Input | Output | Priority |
|---|-------|--------|----------|
| V1 | [Default] Lý do/tháng **chưa từng Save** checkbox mới — mở popup 説明 | `checkbox.休暇申請と重複時申請不可=OFF` (default lúc release) | H |
| V2 | Bật checkbox cho `出張`, Save, mở lại | Checkbox=ON đúng lý do + tháng | H |
| V3 | Tắt checkbox đã ON, Save | Checkbox=OFF | M |
| V4 | Save checkbox tháng N; mở tháng N+1 và tháng N−1 | N và N+1=`ON`; N−1 vẫn `OFF` (chỉ áp từ N trở đi, không áp quá khứ) | M |
| V5 | Bật lý do A; kiểm tra lý do B | A=ON; B=OFF | M |
| V6 | [Compat] `テキスト入力を必須` đang ON — Save flag overlap mới | `requireComment` vẫn ON; flag overlap lưu đúng | M |
| V7 | Export CSV sau khi ON | Cột `休暇申請と重複時申請不可`=`あり` | L |
| V8 | Import CSV `あり`/`なし` | Checkbox khớp import | L |
| V9 | Import CSV invalid / thiếu cột | Không áp sai; error hoặc giữ cũ; no_crash | L |
| V10 | Bệnh viện A bật; kiểm tra B | B không đổi | L |

### AT0024

| # | Input | Output | Priority |
|---|-------|--------|----------|
| V11 | [その他] その他 flag ON thiếu giờ → blocked | Submit=blocked | H |
| V12 | [その他] その他 flag ON không trùng → success | Submit=success | H |
| V13 | [その他] その他 flag ON trùng 休暇 申請中 → blocked | Submit=blocked | H |
| V14 | [その他] その他 flag ON trùng 休暇 承認済 → blocked | Submit=blocked | M |
| V15 | [その他] その他 flag OFF trùng 休暇 → success | Submit=success | M |
| V16 | [その他] Flag ON + 代償休息 ON vẫn bắt buộc giờ | Submit=blocked | M |
| V17 | [その他] Boundary end=start → success | Submit=success | M |
| V18 | [その他] [Legacy] Default OFF — その他 trùng 休暇 data cũ → success | Submit=success | M |
| V19 | [その他] Partial overlap → blocked | Submit=blocked | L |
| V20 | [その他] Overlap 休暇 user khác → success | Submit=success | L |
| V21 | [その他] Start > End | Submit=blocked | L |
| V22 | [休暇] 休暇 trùng その他 flag ON 申請中 → blocked | Submit=blocked | H |
| V23 | [休暇] 終日休 plan trùng その他 → blocked | Submit=blocked | M |
| V24 | [休暇] 休暇 trùng その他 承認済 → blocked | Submit=blocked | L |
| V25 | [休暇] 休暇 vs その他 flag OFF → success | Submit=success | L |
| V26 | [休暇] 終日休 plan không trùng → success | Submit=success | L |
| V27 | [休暇] 期間で指定 — ngày giữa dải trùng | Submit=blocked | L |
| V28 | [休暇] Regression leave-leave | Submit=blocked | L |

> Trong MH: **その他** rồi **休暇**; mỗi loại H→M→L.

### AT0022

| # | Input | Output | Priority |
|---|-------|--------|----------|
| V29 | [その他] Approve その他 flag ON trùng 休暇 申請中 → blocked | Approve=blocked | H |
| V30 | [その他] Approve その他 flag ON không trùng → success | Approve=success | H |
| V31 | [その他] Approve その他 flag ON trùng 休暇 承認済 → blocked | Approve=blocked | M |
| V32 | [その他] Approve その他 flag OFF dù trùng → success | Approve=success | M |
| V33 | [その他] Approve その他 boundary end=start → success | Approve=success | M |
| V34 | [その他] [Legacy] Approve その他 tạo trước khi bật flag → blocked | Approve=blocked | M |
| V35 | [その他] Approve その他 partial overlap → blocked | Approve=blocked | L |
| V36 | [その他] Approve その他 — 休暇 user khác → success | Approve=success | L |
| V37 | [その他] Approve batch — chỉ overlap blocked | REQ_OVL_OTHER.Approve=blocked | L |
| V38 | [休暇] Approve 休暇 trùng その他 flag ON 申請中 → blocked | Approve=blocked | H |
| V39 | [休暇] Approve 休暇 không trùng → success | Approve=success | H |
| V40 | [休暇] Approve 終日休 plan trùng その他 → blocked | Approve=blocked | M |
| V41 | [休暇] Approve 休暇 flag OFF dù trùng → success | Approve=success | M |
| V42 | [休暇] Approve 休暇 trùng その他 承認済 → blocked | Approve=blocked | L |
| V43 | [休暇] Approve 終日休 plan không trùng → success | Approve=success | L |
| V44 | [休暇] [Legacy] Approve 休暇 tạo trước khi bật flag → blocked | Approve=blocked | L |
| V45 | [休暇] Regression leave-leave approve | Approve=blocked | L |

> Approve web: **その他** rồi **休暇**; success + blocked overlap.

### AP9005 (= parity AT0024 create; chỉ self)

| # | Input | Output | Priority |
|---|-------|--------|----------|
| V46 | [その他] その他 flag ON thiếu giờ → blocked | Submit=blocked | H |
| V47 | [その他] その他 flag ON không trùng → success | Submit=success | H |
| V48 | [その他] その他 flag ON trùng 休暇 申請中 → blocked | Submit=blocked | H |
| V49 | [その他] その他 flag ON trùng 休暇 承認済 → blocked | Submit=blocked | M |
| V50 | [その他] その他 flag OFF trùng 休暇 → success | Submit=success | M |
| V51 | [その他] Flag ON + 代償休息 ON vẫn bắt buộc giờ | Submit=blocked | M |
| V52 | [その他] Boundary end=start → success | Submit=success | M |
| V53 | [その他] [Legacy/Default] Default OFF — その他 trùng 休暇 data cũ → success | Submit=success | M |
| V54 | [その他] Partial overlap → blocked | Submit=blocked | L |
| V55 | [その他] Overlap 休暇 user khác → success | Submit=success | L |
| V56 | [その他] Start > End | Submit=blocked | L |
| V57 | [休暇] 休暇 trùng その他 flag ON 申請中 → blocked | Submit=blocked | H |
| V58 | [休暇] 終日休 plan trùng その他 → blocked | Submit=blocked | M |
| V59 | [休暇] 休暇 trùng その他 承認済 → blocked | Submit=blocked | L |
| V60 | [休暇] 休暇 vs その他 flag OFF → success | Submit=success | L |
| V61 | [休暇] 終日休 plan không trùng → success | Submit=success | L |
| V62 | [休暇] 期間で指定 — ngày giữa dải trùng | Submit=blocked | L |
| V63 | [休暇] Regression leave-leave | Submit=blocked | L |

> Parity AT0024 create; **その他** rồi **休暇**; chỉ self.

### AP9007 (= parity AT0022 approve; BE chung)

| # | Input | Output | Priority |
|---|-------|--------|----------|
| V64 | [その他] Approve その他 flag ON trùng 休暇 申請中 → blocked | Approve=blocked | H |
| V65 | [その他] Approve その他 flag ON không trùng → success | Approve=success | H |
| V66 | [その他] Approve その他 flag ON trùng 休暇 承認済 → blocked | Approve=blocked | M |
| V67 | [その他] Approve その他 flag OFF dù trùng → success | Approve=success | M |
| V68 | [その他] Approve その他 boundary end=start → success | Approve=success | M |
| V69 | [その他] [Legacy] Approve その他 tạo trước khi bật flag → blocked | Approve=blocked | M |
| V70 | [その他] Approve その他 partial overlap → blocked | Approve=blocked | L |
| V71 | [その他] Approve その他 — 休暇 user khác → success | Approve=success | L |
| V72 | [休暇] Approve 休暇 trùng その他 flag ON 申請中 → blocked | Approve=blocked | H |
| V73 | [休暇] Approve 休暇 không trùng → success | Approve=success | H |
| V74 | [休暇] Approve 終日休 plan trùng その他 → blocked | Approve=blocked | M |
| V75 | [休暇] Approve 休暇 flag OFF dù trùng → success | Approve=success | M |
| V76 | [休暇] Approve 休暇 trùng その他 承認済 → blocked | Approve=blocked | L |
| V77 | [休暇] Approve 終日休 plan không trùng → success | Approve=success | L |
| V78 | [休暇] [Legacy] Approve 休暇 tạo trước khi bật flag → blocked | Approve=blocked | L |
| V79 | [休暇] Regression leave-leave approve | Approve=blocked | L |

> Mobile approve parity AT0022; FE không sửa nhưng vẫn test đủ. Không batch.

```
Mode: viewpoint
Sẵn sàng viết TC: Có
Viewpoint: 79 dòng (approve tách 申請種別 + AP9007)
TC: 79 case — MH → 申請種別 → H/M/L
```

---

## 2. Test Case

### Metadata

| Field | Value |
|-------|-------|
| Module (C1) | Attendance |
| Screen (C2) | AT0026, AT0024, AT0022 |
| Creator (C3) | `{{creator_display}}` |
| Screen (C4) | AP9005, AP9007 |

### Precondition chung

```text
office=test_hospital_A
user.employee=EMP_A
user.admin=ADMIN_A
reason=出張
reason_B=学会
date=2026-10-01
plan.start=09:00
plan.end=18:00
checkbox.label=休暇申請と重複時申請不可
// Hệ thống đã chạy: có data/setting cũ; không giả định env trống
```

---

## AT0026

### H

#### TC-01 | [Default] Checkbox mới = OFF khi chưa setting | H | V1

| Field | Value |
|-------|-------|
| Features | AT0026 |
| Sub Features | Default release |
| Preconditions | Precondition chung; `seed.never_configured=true` cho `{reason}` + tháng đang xem |

```text
[DATA]
// Default lúc release — chưa từng Save checkbox mới
reason=出張
month=2026-10
seed.never_configured=true
expected.flag=OFF

[STEPS]
1. Open screen=AT0026  // Mở màn AT0026
2. Select option=その他  // Chọn option その他
3. Select month={month}  // Chọn tháng = 2026-10
4. Select 申請項目={reason}  // Chọn lý do = 出張
5. Click icon=説明  // Mở popup 説明
6. Assert checkbox.休暇申請と重複時申請不可  // Xem giá trị checkbox mới

[EXPECTED]
1. checkbox.休暇申請と重複時申請不可=OFF  // Default lúc release = OFF (spec)
```

#### TC-02 | Bật checkbox và Save | H | V2

| Field | Value |
|-------|-------|
| Features | AT0026 |
| Sub Features | Config checkbox |
| Preconditions | TC-01 / flag đang OFF |

```text
[DATA]
reason=出張
target.flag=ON
month=2026-10

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Select option=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Click icon=説明  // Mở popup 説明
5. Toggle checkbox.休暇申請と重複時申請不可={target.flag}  // Bật checkbox overlap
6. Click Save  // Lưu
7. Open screen=AT0026  // Mở lại
8. Select 申請項目={reason}  // Chọn lại 出張
9. Click icon=説明  // Mở lại popup

[EXPECTED]
1. Save=success  // Lưu thành công
2. checkbox.休暇申請と重複時申請不可=ON  // Vẫn ON sau khi mở lại
```

### M

#### TC-03 | Tắt checkbox và Save | M | V3

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | Config checkbox | flag ON |

```text
[DATA]
reason=出張
target.flag=OFF

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Select 申請項目={reason}  // Chọn 出張
3. Click icon=説明  // Mở popup
4. Toggle checkbox.休暇申請と重複時申請不可={target.flag}  // Tắt checkbox
5. Click Save  // Lưu
6. Click icon=説明  // Mở lại popup

[EXPECTED]
1. Save=success  // Lưu thành công
2. checkbox.休暇申請と重複時申請不可=OFF  // Đã OFF
```

#### TC-04 | Setting tháng N áp từ N trở đi; tháng quá khứ không đổi | M | V4

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | Config theo tháng | tháng 2026-09 / 2026-11 chưa chỉnh riêng |

```text
[DATA]
reason=出張
month_N=2026-10
month_N1=2026-11
month_prev=2026-09
target.flag=ON

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Select month={month_N}  // Chọn tháng 10
3. Select 申請項目={reason}  // Chọn 出張
4. Click icon=説明  // Mở popup
5. Toggle checkbox.休暇申請と重複時申請不可={target.flag}  // Bật
6. Click Save  // Lưu tháng 10 — AT0026 copy giá trị từ N trở đi
7. Select month={month_N}  // Ở lại tháng 10
8. Click icon=説明  // Mở lại popup tháng 10
9. Select month={month_N1}  // Chuyển tháng 11 (từ N trở đi)
10. Select 申請項目={reason}  // Chọn 出張
11. Click icon=説明  // Mở popup tháng 11
12. Select month={month_prev}  // Chuyển tháng 9 (quá khứ)
13. Select 申請項目={reason}  // Chọn 出張
14. Click icon=説明  // Mở popup tháng 9

[EXPECTED]
1. month_N.checkbox=ON  // Tháng 10 = ON (tháng Save)
2. month_N1.checkbox=ON  // Tháng 11 = ON (từ N trở đi được lưu theo giá trị N)
3. month_prev.checkbox=OFF  // Tháng 9 vẫn OFF (tháng quá khứ không bị copy)
```

#### TC-05 | Bật lý do A, lý do B không đổi | M | V5

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | Config theo lý do | A+B đang OFF |

```text
[DATA]
reason_A=出張
reason_B=学会
target.flag=ON

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Select 申請項目={reason_A}  // Chọn 出張
3. Click icon=説明  // Mở popup A
4. Toggle checkbox.休暇申請と重複時申請不可={target.flag}  // Bật cho A
5. Click Save  // Lưu
6. Select 申請項目={reason_B}  // Chọn 学会
7. Click icon=説明  // Mở popup B

[EXPECTED]
1. reason_A.checkbox=ON  // 出張 = ON
2. reason_B.checkbox=OFF  // 学会 vẫn OFF
```

#### TC-06 | [Compat] Save flag mới không đổi requireComment | M | V6

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | Compat setting cũ | `テキスト入力を必須` đang ON cho `{reason}` |

```text
[DATA]
reason=出張
seed.requireComment=ON
target.flag=ON

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Select 申請項目={reason}  // Chọn 出張
3. Click icon=説明  // Mở popup
4. Assert checkbox.テキスト入力を必須にする=ON  // Xác nhận setting cũ đang ON
5. Toggle checkbox.休暇申請と重複時申請不可={target.flag}  // Bật flag mới
6. Click Save  // Lưu
7. Click icon=説明  // Mở lại popup

[EXPECTED]
1. checkbox.休暇申請と重複時申請不可=ON  // Flag mới đã lưu
2. checkbox.テキスト入力を必須にする=ON  // Setting cũ không bị tắt
```

### L

#### TC-07 | CSV export cột = あり | L | V7

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | CSV export | flag ON đã Save |

```text
[DATA]
reason=出張
seed.flag=ON
csv.column=休暇申請と重複時申請不可
csv.value=あり

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Export CSV option=その他  // Export CSV その他
3. Open file  // Mở file
4. Assert csv.column={csv.column}  // Kiểm tra cột flag

[EXPECTED]
1. csv.column.value={csv.value}  // = あり
```

#### TC-08 | CSV import あり | L | V8

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | CSV import | file hợp lệ |

```text
[DATA]
file=other_flag_on.csv
import.col.休暇申請と重複時申請不可=あり
reason=出張

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Import file={file}  // Import CSV
3. Select 申請項目={reason}  // Chọn 出張
4. Click icon=説明  // Mở popup

[EXPECTED]
1. Import=success  // Import OK
2. checkbox.休暇申請と重複時申請不可=ON  // Khớp import
```

#### TC-09 | CSV import invalid | L | V9

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | CSV import invalid | file invalid |

```text
[DATA]
file=other_flag_invalid.csv
import.col.休暇申請と重複時申請不可=xyz

[STEPS]
1. Open screen=AT0026  // Mở AT0026
2. Import file={file}  // Import file invalid

[EXPECTED]
1. Import=error_or_keep_old  // Không áp giá trị sai
2. App=no_crash  // Không crash
```

#### TC-10 | Multi-hospital độc lập | L | V10

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0026 | Multi-hospital | 2 office |

```text
[DATA]
reason=出張
office_A=test_hospital_A
office_B=test_hospital_B
target.flag=ON

[STEPS]
1. Login office={office_A}  // Đăng nhập BV A
2. Open screen=AT0026  // Mở AT0026
3. Select 申請項目={reason}  // Chọn 出張
4. Toggle checkbox.休暇申請と重複時申請不可={target.flag}  // Bật
5. Click Save  // Lưu A
6. Login office={office_B}  // Đăng nhập BV B
7. Open screen=AT0026  // Mở AT0026 B
8. Select 申請項目={reason}  // Chọn 出張
9. Click icon=説明  // Mở popup B

[EXPECTED]
1. office_A.checkbox=ON  // A = ON
2. office_B.checkbox=OFF  // B không bị ảnh hưởng
```

---

## AT0024

> Thứ tự: **申請種別=その他** (H→M→L) rồi **申請種別=休暇** (H→M→L) — mỗi loại = 1 màn trong code; không xen kẽ.

### 申請種別=その他

### H

#### TC-11 | その他 flag ON thiếu giờ → blocked | H | V11
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag ON (TC-02) |

```text
[DATA]
reason=出張
date=2026-10-01
start=
end=
seed.flag=ON

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Clear Start  // Để trống Start
6. Clear End  // Để trống End
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn vì thiếu giờ
2. Code=AT0024_E063  // Đúng mã bắt buộc giờ
```

#### TC-12 | その他 flag ON không trùng → success | H | V12
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag ON; không có 休暇 overlap |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:00
end=10:00
seed.flag=ON

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:00
6. Input End={end}  // End=10:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Gửi thành công
2. request.status=申請中  // Đang chờ duyệt
```

#### TC-13 | その他 flag ON trùng 休暇 申請中 → blocked | H | V13
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag ON; existing leave theo DATA |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中
existing.leave.user=EMP_A

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:30
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn vì trùng 休暇
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

### M

#### TC-14 | その他 flag ON trùng 休暇 承認済 → blocked | M | V14
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag ON; leave 承認済 |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=承認済

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:30
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

#### TC-15 | その他 flag OFF trùng 休暇 → success | M | V15
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag OFF; có leave overlap |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:00
seed.flag=OFF
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Không check overlap khi OFF
```

#### TC-16 | Flag ON + 代償休息 ON vẫn bắt buộc giờ | M | V16
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag ON; compensatory ON |

```text
[DATA]
reason=出張
date=2026-10-01
start=
end=
seed.flag=ON
seed.compensatory_rest=ON

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn lý do
4. Input Date={date}  // Nhập ngày
5. Clear Start  // Trống Start
6. Clear End  // Trống End
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Vẫn bắt buộc giờ
2. Code=AT0024_E063  // E063
```

#### TC-17 | Boundary end=start → success | M | V17
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag ON; leave 09:00–10:00 |

```text
[DATA]
reason=出張
date=2026-10-01
start=10:00
end=11:00
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=10:00
6. Input End={end}  // End=11:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Liền kề không tính overlap
```

#### TC-18 | [Legacy] Default OFF — その他 trùng 休暇 data cũ → success | M | V18
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | flag never ON; leave tồn tại từ trước |

```text
[DATA]
// Data cũ + flag chưa bật (default OFF) — giữ hành vi cũ
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=OFF
seed.never_configured=true
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中
existing.leave.created_before_release=true

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:30
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Không chặn cross-type khi default OFF
```


### L

#### TC-19 | Partial overlap → blocked | L | V19
```text
[DATA]
reason=出張
date=2026-10-01
start=10:30
end=12:00
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=10:30
6. Input End={end}  // End=12:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Partial overlap vẫn chặn
2. Code=AT0024_E021  // Mã overlap
```

| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | L |

#### TC-20 | Overlap 休暇 user khác → success | L | V20
```text
[DATA]
reason=出張
date=2026-10-01
start=09:00
end=10:00
seed.flag=ON
existing.leave.user=EMP_B
existing.leave.start=09:00
existing.leave.end=10:00
actor.user=EMP_A

[STEPS]
1. Login user={actor.user}  // Login EMP_A
2. Open screen=AT0024  // Mở AT0024
3. Select 申請種別=その他  // Chọn その他
4. Select 申請項目={reason}  // Chọn 出張
5. Input Date={date}  // Nhập ngày
6. Input Start={start}  // Start=09:00
7. Input End={end}  // End=10:00
8. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Chỉ so cùng user
```

| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | L |

#### TC-21 | Start > End | L | V21
```text
[DATA]
reason=出張
date=2026-10-01
start=11:00
end=09:00
seed.flag=ON

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=11:00
6. Input End={end}  // End=09:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Giờ không hợp lệ
2. App=no_crash  // Không crash
```

| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AT0024 | 申請種別=その他 | L |

---

### 申請種別=休暇

### H

#### TC-22 | 休暇 trùng その他 flag ON 申請中 → blocked | H | V22
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AT0024 | 申請種別=休暇 | flag ON; existing その他 theo DATA |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.other.reason=出張

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn vì trùng その他
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```


### M

#### TC-23 | 終日休 plan trùng その他 → blocked | M | V23
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AT0024 | 申請種別=休暇 | flag ON; plan + その他 theo DATA |

```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=休暇  // Chọn 休暇
3. Select leave.type={leave.type}  // Chọn 終日休
4. Input Date={date}  // Nhập ngày
5. Click Submit  // Gửi (không nhập giờ)

[EXPECTED]
1. Submit=blocked  // Plan overlap その他
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

### L

#### TC-24 | 休暇 trùng その他 承認済 → blocked | L | V24
```text
[DATA]
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=承認済

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AT0024 | 申請種別=休暇 | L |

#### TC-25 | 休暇 vs その他 flag OFF → success | L | V25
```text
[DATA]
date=2026-10-01
start=09:30
end=10:30
seed.flag=OFF
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Flag OFF không chặn
```

| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AT0024 | 申請種別=休暇 | L |

#### TC-26 | 終日休 plan không trùng → success | L | V26
```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=18:30
existing.other.end=19:00
existing.other.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=休暇  // Chọn 休暇
3. Select leave.type={leave.type}  // 終日休
4. Input Date={date}  // Nhập ngày
5. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Plan không overlap
```

| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AT0024 | 申請種別=休暇 | L |

#### TC-27 | 期間で指定 — ngày giữa dải trùng | L | V27
```text
[DATA]
date_from=2026-10-01
date_to=2026-10-03
start=09:30
end=10:30
seed.flag=ON
existing.other.date=2026-10-02
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=休暇  // Chọn 休暇
3. Select mode=期間で指定  // Chọn khoảng ngày
4. Input DateFrom={date_from}  // Từ 01
5. Input DateTo={date_to}  // Đến 03
6. Input Start={start}  // Start=09:30
7. Input End={end}  // End=10:30
8. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Có ngày trong dải trùng
2. Code=AT0024_E021  // Mã overlap
```

| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AT0024 | 申請種別=休暇 | L |

#### TC-28 | Regression leave-leave | L | V28
```text
[DATA]
date=2026-10-01
start=09:30
end=10:30
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở AT0024
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Leave-leave cũ
2. Code=AT0024_E003  // E003 không đổi
```

| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AT0024 | 申請種別=休暇 | L |

## AT0022

> Approve web. Thứ tự: **申請種別=その他** rồi **申請種別=休暇**; trong mỗi loại H→M→L.
> Case success + blocked overlap tương tự matrix create AT0024 (áp tại thời điểm approve).

### 申請種別=その他

### H

#### TC-29 | Approve その他 flag ON trùng 休暇 申請中 → blocked | H | V29

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag ON; cả 2 request 申請中 trùng giờ |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022 approve
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn approve vì trùng 休暇
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

#### TC-30 | Approve その他 flag ON không trùng → success | H | V30

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag ON; không overlap 休暇 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
target.request=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Duyệt thành công
2. request.status=承認済  // Đã duyệt
```

### M

#### TC-31 | Approve その他 flag ON trùng 休暇 承認済 → blocked | M | V31

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag ON; leave 承認済 overlap |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:30
existing.other.end=10:30
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=承認済
target.request=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

#### TC-32 | Approve その他 flag OFF dù trùng → success | M | V32

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag OFF; có leave overlap |

```text
[DATA]
date=2026-10-01
seed.flag=OFF
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
target.request=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Flag OFF không chặn
```

#### TC-33 | Approve その他 boundary end=start → success | M | V33

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag ON; leave 09:00–10:00; その他 10:00–11:00 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=10:00
existing.other.end=11:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
target.request=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Liền kề không tính overlap
```

#### TC-34 | [Legacy] Approve その他 tạo trước khi bật flag → blocked | M | V34

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | request cũ; flag nay ON; trùng leave |

```text
[DATA]
// Request tạo trước khi bật flag — approve vẫn chặn
date=2026-10-01
existing.other.created_when_flag=OFF
existing.other.created_before_release=true
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
seed.flag_now=ON
target.request=その他

[STEPS]
1. Assert AT0026 checkbox.休暇申請と重複時申請不可=ON  // Flag hiện ON
2. Login user=ADMIN_A  // Login Admin
3. Open screen=AT0022  // Mở AT0022
4. Select request={target.request} date={date}  // Chọn その他 cũ
5. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Vẫn chặn (áp dụng request tạo trước khi bật)
2. Code=AT0022_E046  // E046
```

### L

#### TC-35 | Approve その他 partial overlap → blocked | L | V35

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag ON; partial overlap leave |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=10:30
existing.other.end=12:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中
target.request=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Partial overlap vẫn chặn
2. Code=AT0022_E046  // E046
```

#### TC-36 | Approve その他 — 休暇 user khác → success | L | V36

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag ON; leave của EMP_B; approve EMP_A |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.user=EMP_A
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.user=EMP_B
existing.leave.start=09:00
existing.leave.end=10:00
target.request=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} user=EMP_A date={date}  // Chọn その他 EMP_A
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Chỉ so cùng user
```

#### TC-37 | Approve batch — chỉ overlap blocked | L | V37

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=その他 | flag ON; 1 その他 overlap + 1 OK |

```text
[DATA]
date=2026-10-01
seed.flag=ON
batch.request_overlap=REQ_OVL_OTHER
batch.request_ok=REQ_OK_OTHER
batch.type=その他

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={batch.request_overlap}  // Chọn overlap
4. Select request={batch.request_ok}  // Chọn OK
5. Click Approve batch  // Approve batch

[EXPECTED]
1. REQ_OVL_OTHER.Approve=blocked  // Overlap bị chặn
2. REQ_OK_OTHER.Approve=success  // Còn lại OK
```

### 申請種別=休暇

### H

#### TC-38 | Approve 休暇 trùng その他 flag ON 申請中 → blocked | H | V38

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | flag ON; cả 2 申請中 trùng giờ |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=休暇

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

#### TC-39 | Approve 休暇 không trùng → success | H | V39

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | flag ON; không overlap その他 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
target.request=休暇

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Duyệt thành công
2. request.status=承認済  // Đã duyệt
```

### M

#### TC-40 | Approve 終日休 plan trùng その他 → blocked | M | V40

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | flag ON; 終日休 plan overlap その他 |

```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.type=終日休
existing.leave.status=申請中
target.request=休暇

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} leave.type={leave.type} date={date}  // Chọn 終日休
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Plan overlap その他
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

#### TC-41 | Approve 休暇 flag OFF dù trùng → success | M | V41

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | flag OFF; có その他 overlap |

```text
[DATA]
date=2026-10-01
seed.flag=OFF
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=休暇

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Flag OFF không chặn
```

### L

#### TC-42 | Approve 休暇 trùng その他 承認済 → blocked | L | V42

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | flag ON; その他 承認済 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=承認済
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=休暇

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

#### TC-43 | Approve 終日休 plan không trùng → success | L | V43

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | flag ON; plan không overlap |

```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=18:30
existing.other.end=19:00
existing.other.status=申請中
existing.leave.type=終日休
existing.leave.status=申請中
target.request=休暇

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request} leave.type={leave.type} date={date}  // Chọn 終日休
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Plan không overlap
```

#### TC-44 | [Legacy] Approve 休暇 tạo trước khi bật flag → blocked | L | V44

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | 休暇 cũ; flag nay ON; trùng その他 |

```text
[DATA]
date=2026-10-01
existing.leave.created_when_flag=OFF
existing.leave.created_before_release=true
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
seed.flag_now=ON
target.request=休暇

[STEPS]
1. Assert AT0026 checkbox.休暇申請と重複時申請不可=ON  // Flag hiện ON
2. Login user=ADMIN_A  // Login Admin
3. Open screen=AT0022  // Mở AT0022
4. Select request={target.request} date={date}  // Chọn 休暇 cũ
5. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Vẫn chặn
2. Code=AT0022_E046  // E046
```

#### TC-45 | Regression leave-leave approve | L | V45

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AT0022 | 申請種別=休暇 | 2 休暇 overlap |

```text
[DATA]
date=2026-10-01
existing.leave1.start=09:00
existing.leave1.end=10:00
existing.leave2.start=09:30
existing.leave2.end=10:30
target.request=leave2

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen=AT0022  // Mở AT0022
3. Select request={target.request}  // Chọn 休暇 trùng
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Leave-leave cũ
2. Code=AT0022_E016  // E016 không đổi
```


## AP9005

> Parity create **AT0024**. Actor luôn = bản thân (`EMP_A`). **N/A:** request hộ người khác (chỉ web AT0024).
> Thứ tự: **申請種別=その他** (H→M→L) rồi **申請種別=休暇** (H→M→L) — không xen kẽ.

### 申請種別=その他

### H

#### TC-46 | その他 flag ON thiếu giờ → blocked | H | V46
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag ON; self only |

```text
[DATA]
reason=出張
date=2026-10-01
start=
end=
seed.flag=ON
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005 (mobile)
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Clear Start  // Để trống Start
6. Clear End  // Để trống End
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn vì thiếu giờ (parity AT0024)
2. Code=AT0024_E063  // Đúng mã bắt buộc giờ
```

#### TC-47 | その他 flag ON không trùng → success | H | V47
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag ON; không có 休暇 overlap |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:00
end=10:00
seed.flag=ON
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:00
6. Input End={end}  // End=10:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Gửi thành công
2. request.status=申請中  // Đang chờ duyệt
```

#### TC-48 | その他 flag ON trùng 休暇 申請中 → blocked | H | V48
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag ON; existing leave theo DATA |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中
existing.leave.user=EMP_A
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:30
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn vì trùng 休暇
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

### M

#### TC-49 | その他 flag ON trùng 休暇 承認済 → blocked | M | V49
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag ON; leave 承認済 |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=承認済
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:30
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

#### TC-50 | その他 flag OFF trùng 休暇 → success | M | V50
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag OFF; có leave overlap |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:00
seed.flag=OFF
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Không check overlap khi OFF
```

#### TC-51 | Flag ON + 代償休息 ON vẫn bắt buộc giờ | M | V51
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag ON; compensatory ON |

```text
[DATA]
reason=出張
date=2026-10-01
start=
end=
seed.flag=ON
seed.compensatory_rest=ON
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn lý do
4. Input Date={date}  // Nhập ngày
5. Clear Start  // Trống Start
6. Clear End  // Trống End
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Vẫn bắt buộc giờ
2. Code=AT0024_E063  // E063
```

#### TC-52 | Boundary end=start → success | M | V52
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag ON; leave 09:00–10:00 |

```text
[DATA]
reason=出張
date=2026-10-01
start=10:00
end=11:00
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=10:00
6. Input End={end}  // End=11:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Liền kề không tính overlap
```

#### TC-53 | [Legacy/Default] Default OFF — その他 trùng 休暇 data cũ → success | M | V53
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | flag never ON; leave tồn tại từ trước |

```text
[DATA]
// Data cũ + flag chưa bật (default OFF) — giữ hành vi cũ trên mobile
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=OFF
seed.never_configured=true
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中
existing.leave.created_before_release=true
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=09:30
6. Input End={end}  // End=10:30
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Không chặn cross-type khi default OFF
```


### L

#### TC-54 | Partial overlap → blocked | L | V54
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | Precondition chung; self |

```text
[DATA]
reason=出張
date=2026-10-01
start=10:30
end=12:00
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=10:30
6. Input End={end}  // End=12:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Partial overlap vẫn chặn
2. Code=AT0024_E021  // Mã overlap
```

#### TC-55 | Overlap 休暇 user khác → success | L | V55
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | EMP_B có leave; actor=EMP_A self |

```text
[DATA]
// Mobile chỉ self — vẫn không bị chặn bởi 休暇 của user khác
reason=出張
date=2026-10-01
start=09:00
end=10:00
seed.flag=ON
existing.leave.user=EMP_B
existing.leave.start=09:00
existing.leave.end=10:00
actor.user=EMP_A
screen=AP9005

[STEPS]
1. Login user={actor.user}  // Login EMP_A (self)
2. Open screen={screen}  // Mở AP9005
3. Select 申請種別=その他  // Chọn その他
4. Select 申請項目={reason}  // Chọn 出張
5. Input Date={date}  // Nhập ngày
6. Input Start={start}  // Start=09:00
7. Input End={end}  // End=10:00
8. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Chỉ so cùng user (parity AT0024)
```

#### TC-56 | Start > End | L | V56
| Features | Sub Features | 申請種別=その他 |
|----------|--------------|---------------|
| AP9005 | 申請種別=その他 | Precondition chung; self |

```text
[DATA]
reason=出張
date=2026-10-01
start=11:00
end=09:00
seed.flag=ON
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=その他  // Chọn その他
3. Select 申請項目={reason}  // Chọn 出張
4. Input Date={date}  // Nhập ngày
5. Input Start={start}  // Start=11:00
6. Input End={end}  // End=09:00
7. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Giờ không hợp lệ
2. App=no_crash  // Không crash
```

---

### 申請種別=休暇

### H

#### TC-57 | 休暇 trùng その他 flag ON 申請中 → blocked | H | V57
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AP9005 | 申請種別=休暇 | flag ON; existing その他 theo DATA |

```text
[DATA]
reason=出張
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.other.reason=出張
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn vì trùng その他
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```


### M

#### TC-58 | 終日休 plan trùng その他 → blocked | M | V58
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AP9005 | 申請種別=休暇 | flag ON; plan + その他 theo DATA |

```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=休暇  // Chọn 休暇
3. Select leave.type={leave.type}  // Chọn 終日休
4. Input Date={date}  // Nhập ngày
5. Click Submit  // Gửi (không nhập giờ)

[EXPECTED]
1. Submit=blocked  // Plan overlap その他
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

### L

#### TC-59 | 休暇 trùng その他 承認済 → blocked | L | V59
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AP9005 | 申請種別=休暇 | Precondition chung; self |

```text
[DATA]
date=2026-10-01
start=09:30
end=10:30
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=承認済
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Chặn
2. Code=AT0024_E021  // Mã overlap
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

#### TC-60 | 休暇 vs その他 flag OFF → success | L | V60
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AP9005 | 申請種別=休暇 | Precondition chung; self |

```text
[DATA]
date=2026-10-01
start=09:30
end=10:30
seed.flag=OFF
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Flag OFF không chặn
```

#### TC-61 | 終日休 plan không trùng → success | L | V61
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AP9005 | 申請種別=休暇 | Precondition chung; self |

```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=18:30
existing.other.end=19:00
existing.other.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=休暇  // Chọn 休暇
3. Select leave.type={leave.type}  // 終日休
4. Input Date={date}  // Nhập ngày
5. Click Submit  // Gửi

[EXPECTED]
1. Submit=success  // Plan không overlap
```

#### TC-62 | 期間で指定 — ngày giữa dải trùng | L | V62
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AP9005 | 申請種別=休暇 | Precondition chung; self |

```text
[DATA]
date_from=2026-10-01
date_to=2026-10-03
start=09:30
end=10:30
seed.flag=ON
existing.other.date=2026-10-02
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=休暇  // Chọn 休暇
3. Select mode=期間で指定  // Chọn khoảng ngày
4. Input DateFrom={date_from}  // Từ 01
5. Input DateTo={date_to}  // Đến 03
6. Input Start={start}  // Start=09:30
7. Input End={end}  // End=10:30
8. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Có ngày trong dải trùng
2. Code=AT0024_E021  // Mã overlap
```

#### TC-63 | Regression leave-leave | L | V63
| Features | Sub Features | 申請種別=休暇 |
|----------|--------------|---------------|
| AP9005 | 申請種別=休暇 | Precondition chung; self |

```text
[DATA]
date=2026-10-01
start=09:30
end=10:30
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
screen=AP9005
actor=self

[STEPS]
1. Open screen={screen}  // Mở AP9005
2. Select 申請種別=休暇  // Chọn 休暇
3. Input Date={date}  // Nhập ngày
4. Input Start={start}  // Start=09:30
5. Input End={end}  // End=10:30
6. Click Submit  // Gửi

[EXPECTED]
1. Submit=blocked  // Leave-leave cũ
2. Code=AT0024_E003  // E003 không đổi
```


## AP9007

> Mobile approve — **parity AT0022** (BE dùng chung; FE mobile không sửa nhưng **vẫn test đủ**).
> Thứ tự: **申請種別=その他** rồi **申請種別=休暇**. **N/A:** Approve batch (UI web).

### 申請種別=その他

### H

#### TC-64 | Approve その他 flag ON trùng 休暇 申請中 → blocked | H | V64

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | flag ON; cả 2 request 申請中 trùng giờ |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=その他
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007 approve
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn approve vì trùng 休暇
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

#### TC-65 | Approve その他 flag ON không trùng → success | H | V65

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | flag ON; không overlap 休暇 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
target.request=その他
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Duyệt thành công
2. request.status=承認済  // Đã duyệt
```

### M

#### TC-66 | Approve その他 flag ON trùng 休暇 承認済 → blocked | M | V66

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | flag ON; leave 承認済 overlap |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:30
existing.other.end=10:30
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=承認済
target.request=その他
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Message chặn その他
```

#### TC-67 | Approve その他 flag OFF dù trùng → success | M | V67

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | flag OFF; có leave overlap |

```text
[DATA]
date=2026-10-01
seed.flag=OFF
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
target.request=その他
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Flag OFF không chặn
```

#### TC-68 | Approve その他 boundary end=start → success | M | V68

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | flag ON; leave 09:00–10:00; その他 10:00–11:00 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=10:00
existing.other.end=11:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
target.request=その他
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Liền kề không tính overlap
```

#### TC-69 | [Legacy] Approve その他 tạo trước khi bật flag → blocked | M | V69

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | request cũ; flag nay ON; trùng leave |

```text
[DATA]
// Request tạo trước khi bật flag — approve vẫn chặn
date=2026-10-01
existing.other.created_when_flag=OFF
existing.other.created_before_release=true
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
seed.flag_now=ON
target.request=その他
screen=AP9007

[STEPS]
1. Assert AT0026 checkbox.休暇申請と重複時申請不可=ON  // Flag hiện ON
2. Login user=ADMIN_A  // Login Admin
3. Open screen={screen}  // Mở AP9007
4. Select request={target.request} date={date}  // Chọn その他 cũ
5. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Vẫn chặn (áp dụng request tạo trước khi bật)
2. Code=AT0022_E046  // E046
```

### L

#### TC-70 | Approve その他 partial overlap → blocked | L | V70

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | flag ON; partial overlap leave |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=10:30
existing.other.end=12:00
existing.other.status=申請中
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中
target.request=その他
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn その他
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Partial overlap vẫn chặn
2. Code=AT0022_E046  // E046
```

#### TC-71 | Approve その他 — 休暇 user khác → success | L | V71

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=その他 | flag ON; leave của EMP_B; approve EMP_A |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.user=EMP_A
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.user=EMP_B
existing.leave.start=09:00
existing.leave.end=10:00
target.request=その他
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} user=EMP_A date={date}  // Chọn その他 EMP_A
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Chỉ so cùng user
```

### 申請種別=休暇

### H

#### TC-72 | Approve 休暇 trùng その他 flag ON 申請中 → blocked | H | V72

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | flag ON; cả 2 申請中 trùng giờ |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=休暇
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

#### TC-73 | Approve 休暇 không trùng → success | H | V73

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | flag ON; không overlap その他 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.leave.start=09:00
existing.leave.end=10:00
existing.leave.status=申請中
target.request=休暇
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Duyệt thành công
2. request.status=承認済  // Đã duyệt
```

### M

#### TC-74 | Approve 終日休 plan trùng その他 → blocked | M | V74

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | flag ON; 終日休 plan overlap その他 |

```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.type=終日休
existing.leave.status=申請中
target.request=休暇
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} leave.type={leave.type} date={date}  // Chọn 終日休
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Plan overlap その他
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

#### TC-75 | Approve 休暇 flag OFF dù trùng → success | M | V75

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | flag OFF; có その他 overlap |

```text
[DATA]
date=2026-10-01
seed.flag=OFF
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=休暇
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Flag OFF không chặn
```

### L

#### TC-76 | Approve 休暇 trùng その他 承認済 → blocked | L | V76

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | flag ON; その他 承認済 |

```text
[DATA]
date=2026-10-01
seed.flag=ON
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=承認済
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
target.request=休暇
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} date={date}  // Chọn 休暇
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Chặn
2. Code=AT0022_E046  // E046
3. Message=`指定した時間は既に登録されているその他申請と重複するため、休暇を申請できません。`  // Message chặn 休暇
```

#### TC-77 | Approve 終日休 plan không trùng → success | L | V77

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | flag ON; plan không overlap |

```text
[DATA]
date=2026-10-01
leave.type=終日休
plan.start=09:00
plan.end=18:00
seed.flag=ON
existing.other.start=18:30
existing.other.end=19:00
existing.other.status=申請中
existing.leave.type=終日休
existing.leave.status=申請中
target.request=休暇
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request} leave.type={leave.type} date={date}  // Chọn 終日休
4. Click Approve  // Approve

[EXPECTED]
1. Approve=success  // Plan không overlap
```

#### TC-78 | [Legacy] Approve 休暇 tạo trước khi bật flag → blocked | L | V78

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | 休暇 cũ; flag nay ON; trùng その他 |

```text
[DATA]
date=2026-10-01
existing.leave.created_when_flag=OFF
existing.leave.created_before_release=true
existing.leave.start=09:30
existing.leave.end=10:30
existing.leave.status=申請中
existing.other.start=09:00
existing.other.end=10:00
existing.other.status=申請中
seed.flag_now=ON
target.request=休暇
screen=AP9007

[STEPS]
1. Assert AT0026 checkbox.休暇申請と重複時申請不可=ON  // Flag hiện ON
2. Login user=ADMIN_A  // Login Admin
3. Open screen={screen}  // Mở AP9007
4. Select request={target.request} date={date}  // Chọn 休暇 cũ
5. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Vẫn chặn
2. Code=AT0022_E046  // E046
```

#### TC-79 | Regression leave-leave approve | L | V79

| Features | Sub Features | Preconditions |
|----------|--------------|---------------|
| AP9007 | 申請種別=休暇 | 2 休暇 overlap |

```text
[DATA]
date=2026-10-01
existing.leave1.start=09:00
existing.leave1.end=10:00
existing.leave2.start=09:30
existing.leave2.end=10:30
target.request=leave2
screen=AP9007

[STEPS]
1. Login user=ADMIN_A  // Login Admin
2. Open screen={screen}  // Mở AP9007
3. Select request={target.request}  // Chọn 休暇 trùng
4. Click Approve  // Approve

[EXPECTED]
1. Approve=blocked  // Leave-leave cũ
2. Code=AT0022_E016  // E016 không đổi
```


## 3. Đếm Priority & thứ tự

| Màn | TC | H | M | L | Ghi chú |
|-----|-----|---|---|---|--------|
| AT0026 | 01–10 | 2 | 4 | 4 | Setting |
| AT0024 | 11–28 | 4 | 6 | 8 | Create: その他→休暇 |
| AT0022 | 29–45 | 4 | 6 | 7 | Approve web: その他→休暇 (+ batch) |
| AP9005 | 46–63 | 4 | 6 | 8 | Create mobile parity AT0024 |
| AP9007 | 64–79 | 4 | 6 | 6 | Approve mobile parity AT0022 (no batch) |
| **Tổng** | **79** | **18** | **28** | **33** |

**Thứ tự:** MH → **申請種別** (その他 → 休暇) → H→M→L.

**Default / Legacy / Compat:** TC-01, TC-06, TC-18, TC-34, TC-44, TC-53, TC-69, TC-78.

**AP9007:** không có trong REQ (FE mobile không sửa) nhưng BE chung AT0022 → **bắt buộc test parity**.

---

## 4. Self-check

```
Self-check: Pass with notes
- [x] MH → 申請種別 → H/M/L (create + approve)
- [x] AT0022 success + blocked overlap parity AT0024
- [x] AP9007 parity AT0022 (BE-only / không ghi REQ)
- [x] Default / Legacy / Compat
- [x] auto // diễn giải
Next: cập nhật Google Sheet
```
