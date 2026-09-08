# Quy ước AT FE — web-drjoy

Áp dụng khi implement ticket module AT (勤怠). Đọc code màn lân cận trước khi áp dụng quy ước.

---

## Cấu trúc thư mục

```
src/app/pages/at/atXXXX/
├── atXXXX.component.ts
├── atXXXX.component.html
├── atXXXX.component.scss
├── atXXXX.component.spec.ts
├── atXXXX-*.util.ts          # optional — map/format thuần
├── atXXXX-*-validation.ts    # optional — validate thuần
└── atXXXX-*/                  # sub-component nếu tách UI

src/app/models/at/
├── atXXXX-models.ts          # DTO riêng màn
└── LogCheckin.ts             # model dùng chung nhiều màn

src/app/services/
└── attendance.service.ts     # API AT — file lớn, chỉ thêm method cần thiết

src/assets/i18n/
├── ja.json
└── en.json                   # AT: copy chuỗi ja

src/assets/examples/attendance/
├── sjis/
└── utf8/
```

**Shared AT:** `src/app/pages/at/shared/` — constant, helper, date picker dùng chung.

---

## Naming

| Loại | Quy ước | Ví dụ |
|------|---------|-------|
| Component class | `AtXXXXComponent` hoặc `ATXXXXComponent` | `At0026Component` |
| Selector | `app-atXXXX` | `app-at0026` |
| Biến state màn | prefix `atXXXX` | `at0026MonthSelected` |
| Feature con | prefix rõ ràng | `at0026SIModalCopyOpen` (SI = Setting Import) |
| i18n key | `ATXXXX.SECTION.KEY` | `AT0026.SETTING_IMPORT.COPY.TITLE` |
| Plan file | `docs/plans/ATXXXX_<feature>.md` | `AT0026_setting_import_feature.md` |

Join label tiếng Nhật nhiều mục: dấu **`、`** (comma fullwidth JP), không phải `,`.

---

## Angular

- **Version:** Angular 19 (`@angular/*` 19.2.x)
- **Component:** `standalone: false` (module-based — giữ pattern hiện có)
- **Forms:** `FormsModule` / template-driven phổ biến trên màn AT cũ
- **RxJS:** `takeUntil(destroy$)` cho subscription trong component lifecycle
- **Moment:** `moment` hoặc `@common/moment-common` (`japanZoneMoment`, …)

---

## Services thường dùng

| Service | Mục đích |
|---------|----------|
| `AttendanceService` | API attendance |
| `DialogService` | Confirm, loading, error popup |
| `ToastService` | Success toast |
| `TranslateService` | i18n `@ngx-translate/core` |
| `Helper` | Date convert, download file text, IE check |
| `SharedValueService` | User session |
| `FirebaseStorage` | Upload file (một số màn) |

### DialogService pattern

```typescript
this.dialogService.showMessageDetail('warning', false, null, 'MSG.CONFIRM', null,
  'MSG.OK', 'MSG.CANCEL').subscribe((dialog: DialogResult) => {
  if (dialog.isOk()) {
    this.dialogService.showLoading(true);
    this.attendanceService.postSomething(payload).pipe(takeUntil(this.destroy$)).subscribe({
      next: () => {
        this.dialogService.showLoading(false);
        this.toastService.showSuccess('MSG.SAVED');
      },
      error: () => {
        this.dialogService.showLoading(false);
        this.dialogService.showError('MSG.ERROR');
      },
    });
  }
});
```

### AttendanceService HTTP

- **JSON:** `this.httpService.get/post/put(...)` wrapper với `HttpStatus` expected
- **Stub phase:** callback `(observer) => { observer.next(...); }` khi BE chưa sẵn
- **Multipart upload:**

```typescript
const formData = new FormData();
formData.append('file', file, file.name);
formData.append('field', value);
const headers = new HttpHeaders().set('Authorization', `Bearer ${this.auth.getCurrentToken()}`);
return this.http.post(url, formData, { observe: 'response', responseType: 'json', headers }, true);
// tham số `true` = resetHeader — cần gắn Bearer thủ công
```

---

## Modal / UI pattern

Ưu tiên **mirror màn AT lân cận** trước khi chọn lib mới:

| Pattern | Khi dùng |
|---------|----------|
| `*ngIf` modal trong `.html` + flag boolean | AT0026 setting import — custom modal Bootstrap |
| `DialogService.showMessageDetail` | Confirm đơn giản |
| `NgbModal` | Một số màn dùng ng-bootstrap |

Modal chuẩn AT0026:
- Header: title + mô tả + nút **X**
- Body: grid label/value 2 cột
- Footer: primary (cam) trái + **キャンセル** phải
- Đóng: X, Cancel, sau submit thành công — không bắt buộc click-outside

**Pulldown trigger:** mirror class/pattern có sẵn (vd. `.at0026-csv-export-dropdown`).

---

## i18n

1. Thêm key dưới namespace `ATXXXX` trong `ja.json`
2. **Copy y nguyên** sang `en.json` — không dịch sang tiếng Anh cho module AT
3. Dùng key chung nếu đã có: `MSG.OK`, `MSG.CANCEL`, `MSG.SAVED`, `COMMON_LABEL.*`
4. `TranslateService.instant('ATXXXX')` trả object nested — component thường load bundle một lần trong `ngOnInit`

---

## Mirror pattern (quan trọng)

Trước khi viết feature mới, tìm màn tương tự:

| Feature type | Mirror |
|--------------|--------|
| CSV import + template download | AT0049, AT0026 |
| Tab + summary panel | AT0001 |
| Copy setting tháng/jobtype | AT0026 |
| Month picker / LIMIT_NEXT_MONTH | AT0026 (`LIMIT_NEXT_MONTH = 12`) |
| Request reason type enum | `at0026-models.ts` — `EnumReasonOffType` |

Ghi rõ mirror target trong plan và comment ngắn nếu copy logic lớn.

---

## Pure logic — tách file

Tách khi logic:
- Map API → view model (camelCase / snake_case)
- Validate file (type, size, count)
- Parse error body HTTP
- Format display (date `YYYY/M/D`, time `H:mm`, tilde `～`)

Đặt tên: `atXXXX-<domain>.util.ts`, `atXXXX-<domain>-validation.ts`.

Lợi ích: unit test không cần `TestBed`, nhanh và ổn định.

---

## Dirty guard / navigation

Màn có form chỉnh sửa:
- Implement `CanComponentDeactivate`
- Gọi `checkIsLeavingOk()` (helper trong `at/shared`) trước mở modal/submit nếu data dirty
- Pattern: `at0026.component.ts` — `checkIsLeavingOk()`

---

## Constants & shared

- `src/app/pages/at/shared/default-value.ts` — `REQ_STATUS`, `WORKING_PATTERN`, `DATE_FORMAT_*`
- `src/app/pages/at/at0026/at0026.component.ts` — `LIMIT_NEXT_MONTH`, month option builders
- Enum lý do/request: `src/app/models/at/at0026-models.ts`

---

## Coding principles (ticket scope)

1. **Minimize scope** — diff nhỏ, không refactor ngoài ticket
2. **Match surrounding code** — naming, import style, comment level
3. **Stub API** khi BE chưa sẵn — contract trong plan + model TypeScript
4. **Không commit secrets** — environment files
5. **Không tự commit/push** trừ khi user yêu cầu

---

## Lint & chạy local

```bash
npm run dr-dev-jackfruit          # serve drjoy dev
ng test --include='**/at0026/**'  # test một màn
npm test                          # full test (lâu)
```
