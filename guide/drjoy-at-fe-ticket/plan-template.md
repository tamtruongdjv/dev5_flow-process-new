# Kế hoạch Frontend: [TICKET_ID] ATXXXX — [Tên feature ngắn]

> Spec: `[Tên spec / PDF]`
> Figma: [link node Figma] (nếu có)
> Design assets: `docs/plans/design/ATXXXX_*.png` (tuỳ chọn — commit ảnh vào repo)
> Phạm vi: Front-end only (BE contract để stub nếu chưa sẵn)

---

## 1. Mục tiêu

[Mô tả 1–3 câu: user story, thay đổi UI/UX chính, kết quả mong đợi.]

**Trạng thái code hiện tại:** [Đã có gì / cần chỉnh gì / greenfield]

---

## 2. API contract

**Endpoint:** `[METHOD] /api/dr/at/...`

**Request / Payload:**

```json
{
  "field": "type + mô tả"
}
```

| Field | Type | Mô tả |
|-------|------|--------|
| | | |

**Response:**

```json
{
}
```

| HTTP status | Body | FE xử lý |
|-------------|------|----------|
| 200/204 | | |
| 4xx | | |

**Field liên quan (đã có):** [field/endpoint không đổi nhưng ảnh hưởng UI]

---

## 3. Quy tắc hiển thị (business rules)

### 3.1. Điều kiện render chính

```text
[Điều kiện boolean — vd. hasPermission && reasonRemains.length > 0]
```

| Input A | Input B | Kết quả UI |
|---------|---------|------------|
| | | |

### 3.2. Công thức getter (nếu có)

```typescript
get isFeatureEligible(): boolean {
  // ...
}
```

### 3.3. Format hiển thị

| Mục | Label i18n | Format |
|-----|------------|--------|
| | `ATXXXX.KEY` | |

---

## 4. Điều tra code hiện có

- **Component chính:** `src/app/pages/at/atXXXX/atXXXX.component.ts`
- **Mirror / tham chiếu:** [vd. AT0049 — CSV import; AT0001 — tab summary]
- **Service:** `AttendanceService.[methodName]`
- **Model:** `src/app/models/at/...`
- **Pattern UI:** [DialogService modal / *ngIf modal / pulldown / …]

---

## 5. Danh sách file thay đổi

- [ ] `src/app/models/at/atXXXX-models.ts` — DTO
- [ ] `src/app/services/attendance.service.ts` — API method
- [ ] `src/app/pages/at/atXXXX/atXXXX.component.ts` — state/handlers
- [ ] `src/app/pages/at/atXXXX/atXXXX.component.html` — template
- [ ] `src/app/pages/at/atXXXX/atXXXX.component.scss` — style
- [ ] `src/app/pages/at/atXXXX/atXXXX.component.spec.ts` — unit test
- [ ] `src/app/pages/at/atXXXX/atXXXX-*.util.ts` — pure logic (nếu cần)
- [ ] `src/assets/i18n/ja.json` + `en.json` — key `ATXXXX.*`
- [ ] `src/assets/examples/attendance/...` — template tĩnh (nếu cần)

---

## 6. UI layout & interactions

### 6.1. Màn chính / trigger

- [ ] [Mô tả nút/dropdown/tab mới]

### 6.2. Modal / popup / panel

| Vùng | Nội dung |
|------|----------|
| Header | |
| Body | |
| Footer | |

**Quy tắc tương tác:**
- [ ] Default values
- [ ] Enable/disable nút submit
- [ ] Validation client-side (nếu có)

### 6.3. Confirm / Loading / Success / Error

- [ ] Confirm trước API
- [ ] Loading text: `ATXXXX....PROCESSING`
- [ ] Success toast / popup
- [ ] Error list (giới hạn N dòng + download txt nếu spec yêu cầu)

---

## 7. State & handlers

```typescript
// ---- Feature flag / modal ----
atXXXXFeatureOpen = false;

// Handlers chính
openFeatureModal(): void { /* ... */ }
closeFeatureModal(): void { /* ... */ }
validateFeatureForm(): boolean { /* ... */ }
onFeatureSubmit(): void { /* confirm → API → toast → reload */ }
```

**Helper:** [vd. `getJobTypeDisplayLabel(ids)` join bằng `、`]

---

## 8. Service stub

```typescript
// attendance.service.ts
featureApi(req: FeaturePayload): Observable<FeatureResponse> {
  return this.httpService.[method](
    '/api/dr/at/...',
    req,
    HttpStatus.[Expected],
    (observer) => { observer.next(/* stub */); },
  );
}
```

**Multipart (nếu có):** `FormData` + `Authorization: Bearer` thủ công (`resetHeader=true`).

---

## 9. i18n keys

```jsonc
"ATXXXX": {
  "SECTION": {
    "KEY": "日本語ラベル"
  }
}
```

**Rule:** `en.json` copy y nguyên chuỗi `ja.json` cho module AT.

---

## 10. Unit test plan

1. [Test case 1 — mô tả ngắn]
2. [Test case 2]
3. …

**Pure logic** (file riêng nếu tách): map API, validate file, parse error body.

**Component spec:** modal open/close, submit payload, cancel không gọi API.

---

## 11. Luồng dữ liệu (tuỳ chọn)

```mermaid
flowchart TD
  API["GET/POST /api/..."]
  API --> Model["Model / map util"]
  Model --> UI["Component template"]
```

---

## 12. Estimate

| Task | Công số |
|------|---------|
| UI + SCSS | |
| State / submit / validation | |
| Service + DTO | |
| i18n | |
| Unit test | |
| Manual QA + lint | |
| **Tổng** | |

---

## 13. Risks / Open items

- [ ] API/schema placeholder — cần sync BE
- [ ] Design chưa chốt (double confirm, multi-select UX, …)
- [ ] …

---

## 14. Todo checklist triển khai

- [ ] **models** — DTO
- [ ] **service** — stub/API
- [ ] **ts-state** — handlers
- [ ] **html-ui** — template
- [ ] **scss** — style
- [ ] **i18n** — ja + en
- [ ] **tests** — theo §10
- [ ] **manual-qa** — self-test
- [ ] **docs** — BE integration checklist (nếu API mới)

---

## 15. Self-test FE (trước PR)

- [ ] [Scenario manual 1]
- [ ] [Scenario manual 2]

---

## 16. Phạm vi ngoài (out of scope)

- [Item không làm trong ticket này]
