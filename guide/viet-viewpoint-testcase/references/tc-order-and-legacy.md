# Thứ tự TC + coverage hệ thống đang chạy (legacy / default)

Bắt buộc khi mode `viewpoint` / `tc` trên **hệ thống đã có user & data thật** (Attendance / Dr.JOY — không phải greenfield).

---

## 1. Thứ tự sắp xếp TC (và nhóm Viewpoint)

**Cấm:** xếp cả bộ theo Priority toàn cục `H → M → L` (tất cả H trước, rồi M, rồi L).

**Bắt buộc:**

1. **Nhóm theo mã MH** (`Features`: `AT0026` → `AT0024` → `AT0022` → `AP9005` → `AP9007` …).  
   Thứ tự màn = scope / C2 rồi C4 (hoặc luồng: Setting → Create → Approve → Mobile create/approve).
2. **Trong cùng 1 mã MH — nếu có nhiều `申請種別` / loại request** (vd AT0024/AP9005 **create**, AT0022/AP9007 **approve**: `その他` và `休暇` là **2 luồng/màn riêng trong code**):  
   - **Nhóm theo loại request trước** — **không** xen kẽ `その他` ↔ `休暇`.  
   - Thứ tự loại mặc định: `その他` → `休暇` (hoặc theo luồng BA nếu user chỉ định khác).  
   - Ghi rõ trong heading Markdown / `Sub Features` (vd `申請種別=その他`).
3. **Parity mobile ↔ web:** nếu mobile dùng chung BE với web (vd AP9005↔AT0024, AP9007↔AT0022) dù REQ không ghi FE mobile → **vẫn viết đủ TC parity** (trừ khác biệt đã chốt: self-only, không có batch UI…).
4. **Trong cùng 1 nhóm (màn + loại request):** mới xếp `H → M → L`.
5. **Số No.** tăng liên tục theo thứ tự đã sắp.

**Cấm:** trong cùng MH create/approve, xếp theo H toàn MH rồi mới tới M/L nếu điều đó làm **lẫn** các `申請種別`.

### Output Markdown / Sheet

```text
### AT0026
TC … (H → M → L)

### AT0024 / AP9005  (create)
#### 申請種別=その他
TC … (H → M → L)
#### 申請種別=休暇
TC … (H → M → L)

### AT0022 / AP9007  (approve)
#### 申請種別=その他
TC … (success + blocked overlap — parity create)
#### 申請種別=休暇
TC … (success + blocked overlap — parity create)
```

Viewpoint: nhóm theo MH → `申請種別` → H/M/L. **Không** gom mọi H lên đầu; **không** xen kẽ 2 loại request.

---

## 2. Hệ thống đã chạy — 3 nhóm case bắt buộc (khi có setting / data cũ)

Ticket thường **bổ sung** field/setting/validate lên màn đã có. Không chỉ viết “bật setting mới → happy path”.

| Nhóm | Khi nào bắt buộc | Mục tiêu | Ví dụ (#230948 / AT0026) |
|------|------------------|----------|-------------------------|
| **A. Default lúc release** | Spec thêm setting / flag / cột CSV / field mới | Giá trị **mặc định** ngay sau deploy, **trước** khi Admin đổi | Checkbox `休暇申請と重複時申請不可` = **OFF** trên lý do/tháng chưa từng Save; CSV chưa có cột hoặc giá trị mặc định tương đương OFF |
| **B. Legacy / data cũ** | Đã có request, setting, bản ghi tạo **trước** release | Data cũ có bị đổi hành vi / bị chặn / bị hỏng không | Request その他/休暇 tạo trước khi có flag; approve request cũ sau khi bật flag; tháng/lý do đã có setting khác (`requireComment`…) không bị đụng |
| **C. Tương thích setting hiện có** | Cùng màn đã có checkbox/option khác | Bật/tắt feature mới không làm mất setting cũ | `テキスト入力を必須` / `ファイル添付` / `代償休息` vẫn đúng sau khi Save flag mới |

### Quy tắc viết

1. **Mở đầu mỗi màn Setting (vd AT0026):** ≥1 TC/VP **Default lúc release** (nhóm A) — **trước** các case “bật ON rồi Save” nếu chưa có.
2. **Không giả định** môi trường trống: Preconditions/`[DATA]` dùng `existing.*` / `seed.created_before_release=true` khi test legacy.
3. Spec ghi default (OFF/ON/`なし`…) → Expected **literal** đúng default; không ghi mơ hồ “giữ nguyên”.
4. Nếu BA chưa chốt default → **Blocking Q&A**, không đoán.
5. Case “bật setting mới → luồng chính” vẫn cần, nhưng **không thay** nhóm A/B.

### Gợi ý đặt Title

- `[Default] Checkbox mới = OFF khi chưa setting`
- `[Legacy] Request tạo trước release — tạo/approve sau khi bật flag`
- `[Compat] Save flag mới không đổi requireComment`

---

## 3. Self-check nhanh

- [ ] TC/VP **không** sắp H toàn cục; đã **MH → (申請種別 nếu có) → H→M→L**.
- [ ] Create/mobile (AT0024/AP9005…): **không** xen kẽ `その他` và `休暇` trong cùng dải TC.
- [ ] Có setting/field mới → có case **default lúc release**.
- [ ] Có data/request tồn tại trước feature → có case **legacy impact** (hoặc N/A + lý do).
- [ ] Setting cũ cùng màn → có case **compat** hoặc ghi N/A nếu out-of-scope có chủ đích.
