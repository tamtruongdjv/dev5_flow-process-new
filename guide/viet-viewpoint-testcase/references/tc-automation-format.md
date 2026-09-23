# Test Case — format thân thiện Automation + Review

Bắt buộc khi mode `tc` / `sheet`. Mục tiêu kép:

1. **Auto:** script đọc được `key=value` + `Verb Target=Value` (bỏ phần sau `//`).
2. **Review (tester):** mỗi step / assertion có diễn giải **cùng dòng** sau `//` — dễ nhìn, không tách 2 dòng.

Sheet vẫn dùng cột F (Steps) / J (Expected) — không thêm cột mới. Khối `[DATA]` nằm **đầu ô Steps**.

---

## 1. Cấu trúc 1 TC (bắt buộc)

| Phần | Chứa gì | Không chứa |
|------|---------|------------|
| **Preconditions** | Trạng thái trước khi chạy (+ optional `//` tóm tắt) | Kỳ vọng kết quả, BR dài |
| **Test Data (`[DATA]`)** | `key=value` literal / seed (+ optional dòng `//` tóm tắt bộ data) | Câu văn thay cho value |
| **Test Steps (`[STEPS]`)** | Mỗi bước = **1 dòng:** `N. Verb Target=Value  // diễn giải` | Chỉ auto không `//`; hoặc chỉ văn xuôi |
| **Expected (`[EXPECTED]`)** | Mỗi assert = **1 dòng:** `N. target=value  // diễn giải` | Chỉ “theo spec” / “hiển thị đúng” |

### Template trong ô Steps (Markdown / Sheet F)

```text
[DATA]
// Seed nghỉ 09:00–11:00 申請中; request mới 09:30–10:30 lý do 出張
reason=出張
date=2026-09-01
start=09:30
end=10:30
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở màn hình tạo request AT0024
2. Select 申請種別=その他  // Chọn loại request = その他
3. Select 申請項目={reason}  // Chọn lý do = 出張
4. Input Date={date}  // Nhập ngày = 2026-09-01
5. Input Start={start}  // Nhập giờ bắt đầu = 09:30
6. Input End={end}  // Nhập giờ kết thúc = 10:30
7. Click Submit  // Nhấn nút gửi request
```

### Template Expected (ô Expected / Sheet J)

```text
[EXPECTED]
1. Submit=blocked  // Hệ thống chặn gửi request
2. Code=AT0024_E021  // Mã lỗi overlap create
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Đúng message JP khi đã có 休暇 trùng giờ
```

Flat CSV: nối bằng ` / `; **giữ** `// diễn giải` trên cùng “ô logic” với step/assert.

---

## 2. Quy tắc `[DATA]`

1. **Một key / một value** mỗi dòng: `field=value`.
2. Key = tên field / label UI / mã field trong spec.
3. Value = literal sẵn chạy: `HH:mm`, `YYYY-MM-DD`, `申請中` / `承認済`, ON/OFF, mã lỗi.
4. Seed: prefix `existing.` / `seed.`.
5. Step tham chiếu bằng `{key}`.
6. Message exact → `[EXPECTED]`.
7. Không dùng "vd", "khoảng", "ngày X".

**Optional:** dòng `//` ngay dưới `[DATA]` (không thay `key=value`):

```text
[DATA]
// Seed nghỉ phép 09:00–11:00 đang 申請中; request mới 09:30–10:30 lý do 出張
reason=出張
...
```

---

## 3. Quy tắc `[STEPS]` — auto + `//` cùng dòng (bắt buộc)

Mỗi bước **đúng 1 dòng:**

```text
N. [Verb] [Target][=Value|{key}]  // <diễn giải ngắn cho tester>
```

| Phần | Ai đọc | Quy tắc |
|------|--------|---------|
| **Trước `//`** | Script / auto | Chỉ `Verb Target=Value` — ≤ ~12 từ; không "để/vì/đảm bảo" |
| **Sau `//`** | Tester review | 1 câu mô tả thao tác; được nhắc value (`09:30`); **không** nhồi expected / BR dài |

Khoảng trắng: `  // ` (2 space trước `//`) cho dễ nhìn.

### Được / Không được

| Được | Không được |
|------|------------|
| `1. Open screen=AT0024  // Mở màn AT0024` | Chỉ `//` không có phần auto |
| `3. Input Start={start}  // Nhập giờ bắt đầu (=09:30)` | Văn xuôi thuần: `Nhập Start=09:30 rồi gửi…` |
| 1 hành động / 1 số thứ tự | Một số chứa 2+ action |
| `//` giải thích **thao tác** | `//` giải thích kết quả (đưa sang `[EXPECTED]`) |

**Verb:** `Open` · `Select` · `Input` · `Clear` · `Click` · `Toggle` · `Upload` · `Export` · `Import` · `Navigate` · `Login` · `Assert`

**Parser auto:** cắt bỏ từ `//` đến hết dòng (và bỏ dòng chỉ là `// ...`).

> **Không dùng** `note:` (format cũ) — chỉ dùng `//` cùng dòng.

---

## 4. Quy tắc `[EXPECTED]` — auto + `//` cùng dòng (bắt buộc)

```text
N. target=value  // <diễn giải ngắn>
```

1. Phần auto: `Submit=blocked` · `Code=AT0024_E063` · `Message=\`exact\`` · `checkbox=ON`.
2. Message spec → **copy nguyên văn** trước `//`; phần sau `//` chỉ tóm tắt ý.
3. Không expected mơ hồ trước `//` (“hiển thị đúng”).
4. `//` **không** thay thế literal trước `//`.

---

## 5. Preconditions

```text
User=employee (submit)
Admin=available (approve)
Flag 休暇申請と重複時申請不可 for {reason}=ON (đã Save AT0026)
Existing leave: xem [DATA] existing.leave.*
// Đã bật flag overlap tại AT0026; có sẵn 休暇 để tạo tình huống trùng giờ
```

---

## 6. Title / Features

- **Title:** hành vi + kết quả ngắn.
- Data ở `[DATA]`; diễn giải thao tác ở `//` trên step.

---

## 7. Ví dụ đối chiếu

**Trước (khó auto / khó review):**

```text
1. Mở AT0024, chọn その他 → lý do 出張
Expected: Chặn gửi vì overlap; đúng message theo spec
```

**Sau (auto + dễ nhìn):**

```text
[DATA]
// Request その他 09:30–10:30 overlap một phần với 休暇 09:00–11:00 đang 申請中
reason=出張
date=2026-09-01
start=09:30
end=10:30
existing.leave.start=09:00
existing.leave.end=11:00
existing.leave.status=申請中

[STEPS]
1. Open screen=AT0024  // Mở màn hình tạo request AT0024
2. Select 申請種別=その他  // Chọn loại request = その他
3. Select 申請項目={reason}  // Chọn lý do = 出張
4. Input Date={date}  // Nhập ngày = 2026-09-01
5. Input Start={start}  // Nhập giờ bắt đầu = 09:30
6. Input End={end}  // Nhập giờ kết thúc = 10:30
7. Click Submit  // Nhấn gửi request

[EXPECTED]
1. Submit=blocked  // Hệ thống chặn gửi
2. Code=AT0024_E021  // Đúng mã lỗi overlap create
3. Message=`指定した時間は既に登録されている休暇申請と重複するため、その他を申請できません。`  // Đúng message JP khi trùng với 休暇 đã có
```

---

## 8. Self-check nhanh

- [ ] Có `[DATA]` literal (không "ngày X" / "vd").
- [ ] Mỗi step: `N. Verb Target=Value  // diễn giải` (cùng dòng).
- [ ] Mỗi expected: `N. assert  // diễn giải` (cùng dòng).
- [ ] Phần trước `//` không chứa câu giải thích; BR dài không nằm sau `//` của step.
- [ ] Message/code exact nằm **trước** `//` trong `[EXPECTED]`.
- [ ] Không còn format `note:` tách dòng.
- [ ] Seed dùng `existing.*` / `seed.*`.
