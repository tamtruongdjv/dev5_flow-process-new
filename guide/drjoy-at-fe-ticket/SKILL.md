---
name: drjoy-at-fe-ticket
description: >-
  Phân tích, implement và viết unit test ticket FE module AT (勤怠) trong web-drjoy.
  Dùng khi user giao ticket AT mới, spec JP_atXXXX, plan docs/plans/AT*, hoặc yêu cầu
  coding/unit test màn hình AT.
---

# drjoy-at-fe-ticket

Skill xử lý ticket FE module **AT** trong repo `web-drjoy`. Chạy theo phase; user có thể yêu cầu một phase hoặc cả chuỗi.

## Xác định phase

| User nói | Phase |
|----------|-------|
| phân tích, lập plan, điều tra, spec | **1 — Phân tích** |
| implement, coding, code, làm feature | **2 — Coding** |
| unit test, spec, test | **3 — Unit test** |
| làm hết, full ticket | **1 → 2 → 3** (tuần tự) |

Repo root: `c:\Code\web-drjoy` (hoặc workspace root hiện tại).

---

## Phase 1 — Phân tích ticket

### Checklist

```
Task Progress:
- [ ] Parse ATXXXX + ticket # từ spec (vd. #252332 JP_at0026)
- [ ] Đọc docs/plans/ATXXXX*.md nếu đã có
- [ ] Điều tra src/app/pages/at/atXXXX/
- [ ] Điều tra src/app/models/at/ + attendance.service.ts
- [ ] Tìm màn mirror (AT0049 CSV, AT0001 tab/summary, …)
- [ ] Sinh/cập nhật plan theo plan-template.md
- [ ] Liệt kê risks / open items
```

### Bước chi tiết

1. **Parse ticket** — Lấy mã màn `ATXXXX`, ticket ID, link Figma (nếu có).
2. **Đọc plan có sẵn** — `docs/plans/ATXXXX_*.md`. Nếu plan cũ mâu thuẫn design mới, ghi rõ trong plan mới (xem AT0026: popover → modal).
3. **Điều tra code** — Đọc component `.ts/.html`, model, service method liên quan. Ghi **mirror target** (màn/code copy pattern).
4. **Sinh plan** — Dùng [plan-template.md](plan-template.md). Lưu `docs/plans/ATXXXX_<feature_snake>.md`.
5. **Output bắt buộc trước khi code:**
   - Mục tiêu + phạm vi (in / out of scope)
   - API contract (endpoint, payload, response)
   - Business rules (bảng điều kiện UI)
   - Danh sách file thay đổi
   - State/handlers chính
   - Unit test plan (numbered list)
   - Risks / open items

Tham chiếu plan mẫu trong repo:
- `docs/plans/AT0001_paid_leave_usage_summary.md` — API field mới, getter, data flow
- `docs/plans/AT0026_setting_import_feature.md` — modal, stub service, i18n tree
- `docs/plans/AT0026_plan.md` — UI checklist, validation messages

---

## Phase 2 — Coding

Đọc [conventions.md](conventions.md) trước khi viết code.

**Component lớn / tách lớp:** Nếu màn hoặc feature mới vượt ngưỡng God-component (> ~300 dòng `.ts`, ≥2 responsibility nặng) hoặc user xin tách Presentation/Logic/Types — load `@component-architect` **trước** khi nhồi logic vào `.component.ts`. Không tự architect nếu user không yêu cầu và ticket chỉ sửa nhỏ.

### Thứ tự implement

1. **Models** — `src/app/models/at/atXXXX-models.ts` hoặc model chung (`LogCheckin.ts`, …)
2. **Service** — method trong `src/app/services/attendance.service.ts` (stub nếu BE chưa sẵn)
3. **Pure logic** — `*.util.ts`, `*-validation.ts` khi map/validate phức tạp
4. **Component** — `.ts` (state/handlers) → `.html` → `.scss`
5. **i18n** — `src/assets/i18n/ja.json` + `en.json` (**en = chuỗi ja** cho module AT)
6. **Assets** — CSV template: `src/assets/examples/attendance/sjis|utf8/`

### Quy tắc ngắn

- Angular 19, `standalone: false`
- Mirror code có sẵn trước khi viết mới; ghi màn tham chiếu trong PR/plan
- Confirm/loading/error: `DialogService`; success: `ToastService`
- Form dirty: `checkIsLeavingOk()` / `CanComponentDeactivate`
- Scope tối thiểu — không refactor ngoài ticket
- Không commit/push trừ khi user yêu cầu

### Checklist coding

```
- [ ] Model/DTO khớp API contract trong plan
- [ ] Service method + stub (nếu cần)
- [ ] Component state/handlers theo plan
- [ ] Template + SCSS theo design/Figma
- [ ] i18n ja + en (en copy ja)
- [ ] Pure logic tách file nếu phức tạp
```

---

## Phase 3 — Unit test

Đọc [testing.md](testing.md) trước khi viết spec.

### Chiến lược

| Loại | File | Ưu tiên |
|------|------|---------|
| map/format/validate thuần | `*.util.spec.ts`, `*-validation.spec.ts` | Cao |
| modal/submit/state | `atXXXX.component.spec.ts` | Trung bình |
| DOM/template chi tiết | Chỉ khi cần | Thấp |

### Checklist test tối thiểu

```
- [ ] Happy path: API gọi đúng payload model
- [ ] Validation: file rỗng, sai type, quá size, thiếu field
- [ ] Modal open/close / Cancel không gọi API
- [ ] Confirm Cancel không gọi API
- [ ] Error body parse → message/UI đúng
- [ ] Business rule getters (tab eligible, month options, …)
- [ ] Chạy test pass: ng test --include='**/atXXXX/**'
```

Chỉ thêm test có ý nghĩa — không test trivial/obvious.

---

## Phase 4 — Self-test & BE handoff (tùy chọn)

Khi plan có API mới:

1. Thêm **Self-test FE checklist** vào plan (manual QA trước PR)
2. Tạo `docs/plans/ATXXXX_be_integration_checklist.md` — mẫu: `docs/plans/AT0026_be_integration_checklist.md`

---

## Cách gọi skill

```
@drjoy-at-fe-ticket phân tích ticket AT0051 thêm filter mới
@drjoy-at-fe-ticket implement theo docs/plans/AT0026_setting_import_feature.md
@drjoy-at-fe-ticket viết unit test cho at0026 import validation
```

## Tài liệu bổ sung

- [plan-template.md](plan-template.md) — template plan chuẩn
- [conventions.md](conventions.md) — quy ước AT FE
- [testing.md](testing.md) — pattern Jasmine/TestBed
