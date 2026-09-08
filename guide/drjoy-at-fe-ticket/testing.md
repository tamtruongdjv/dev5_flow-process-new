# Unit test AT FE — web-drjoy

Pattern Jasmine + Angular TestBed. Ưu tiên test pure logic trước, component spec sau.

---

## Chiến lược theo loại code

| Code | File spec | TestBed? |
|------|-----------|----------|
| `mapXFromApi`, `formatXDisplay`, `validateX` | `*.util.spec.ts`, `*-validation.spec.ts` | Không |
| Modal open/close, submit, spy service | `atXXXX.component.spec.ts` | Có |
| Template DOM, CSS | Tránh trừ khi spec yêu cầu | Có |

**Nguyên tắc:** Test hành vi và contract — không test implementation trivial.

---

## Pure logic spec (ưu tiên cao)

Mẫu từ `at0001-leave-format.util.spec.ts` và `at0026-import-validation.spec.ts`:

```typescript
import {parseImportRequestSettingErrorBody} from './at0026-import-validation';

describe('at0026-import-validation', () => {
  it('parseImportRequestSettingErrorBody returns CSV errors from HttpError-like wrapper', () => {
    const parsed = parseImportRequestSettingErrorBody({
      error: {
        successCount: 0,
        errors: [{lineNumber: 2, errorCode: 'ERR_X', message: '休暇名を入力してください'}],
      },
    });
    expect(parsed).toEqual({
      successCount: 0,
      errors: [{lineNumber: 2, errorCode: 'ERR_X', message: '休暇名を入力してください'}],
    });
  });

  it('returns null when errors is empty or missing', () => {
    expect(parseImportRequestSettingErrorBody({error: {successCount: 0, errors: []}})).toBeNull();
    expect(parseImportRequestSettingErrorBody(null)).toBeNull();
  });
});
```

**Case cần cover cho util/validation:**
- `null` / `undefined` input
- camelCase và snake_case API field (nếu mapper hỗ trợ cả hai)
- Boundary: file size max, empty file, wrong extension
- Error body: `{ error: {...} }` wrapper vs plain body object

---

## Component spec — setup TestBed

Mẫu từ `at0026.component.spec.ts`:

### Imports cần thiết

```typescript
import {CUSTOM_ELEMENTS_SCHEMA, NgZone} from '@angular/core';
import {ComponentFixture, TestBed, waitForAsync} from '@angular/core/testing';
import {FormsModule} from '@angular/forms';
import {HttpClientTestingModule} from '@angular/common/http/testing';
import {RouterTestingModule} from '@angular/router/testing';
import {TranslateService} from '@ngx-translate/core';
import {of, throwError} from 'rxjs';
```

### Service spies

```typescript
let attendanceSpy: jasmine.SpyObj<AttendanceService>;
let dialogSpy: jasmine.SpyObj<DialogService>;
let toastSpy: jasmine.SpyObj<ToastService>;

attendanceSpy = jasmine.createSpyObj('AttendanceService', [
  'getRequestSettingList',
  'copyRequestSetting',
  'importRequestSettingCsv',
]);
dialogSpy = jasmine.createSpyObj('DialogService', [
  'showMessage', 'showMessageDetail', 'showLoading', 'showError',
]);
toastSpy = jasmine.createSpyObj('ToastService', ['showSuccess']);
dialogSpy.showMessageDetail.and.returnValue(of({ isOk: () => true }));
```

### TranslateServiceStub

Component AT thường gọi `translate.instant('AT0026')` trong `ngOnInit`. Stub phải trả object nested tối thiểu:

```typescript
class TranslateServiceStub {
  instant(key: string): unknown {
    if (key === 'AT0026') {
      return {
        REASON_TYPE: { RC_DAYOFF: 'RC_DAYOFF', /* ... */ },
        CSV_DOWNLOAD: { ENCODE: { SIJS: 'Shift-JIS', UTF8: 'UTF-8' } },
        SETTING_IMPORT: { TEMPLATE_FILE_NAME: 'template.csv' },
        // thêm key component đọc khi init
      };
    }
    return key;
  }
  get(key: string) { return of(this.instant(key)); }
}
```

### TestBed.configureTestingModule

```typescript
TestBed.configureTestingModule({
  imports: [FormsModule, HttpClientTestingModule, RouterTestingModule],
  declarations: [At0026Component, /* child components */],
  providers: [
    { provide: AttendanceService, useValue: attendanceSpy },
    { provide: TranslateService, useClass: TranslateServiceStub },
    { provide: DialogService, useValue: dialogSpy },
    { provide: ToastService, useValue: toastSpy },
    { provide: Helper, useValue: helperSpy },
    { provide: ActivatedRoute, useValue: { snapshot: { queryParams: {} } } },
    Http,
  ],
  schemas: [CUSTOM_ELEMENTS_SCHEMA],  // bỏ qua unknown elements
}).compileComponents();
```

### beforeEach lifecycle

```typescript
beforeEach(waitForAsync(async () => {
  fixture = TestBed.createComponent(At0026Component);
  component = fixture.componentInstance;
  (component as any).userSession = {};
  fixture.detectChanges();
  await fixture.whenStable();
  fixture.detectChanges();
}));
```

---

## Component spec — pattern test case

### Modal open/close

```typescript
it('onSettingImportChooseImport opens import modal', async () => {
  await component.onSettingImportChooseImport();
  expect(component.at0026SIModalImportOpen).toBeTrue();
});

it('closeImportModal closes modal without calling API', () => {
  component.at0026SIModalImportOpen = true;
  component.closeImportModal();
  expect(component.at0026SIModalImportOpen).toBeFalse();
  expect(attendanceSpy.importRequestSettingCsv).not.toHaveBeenCalled();
});
```

### Submit gọi đúng service

```typescript
it('onCopySubmit calls copyRequestSetting with expected payload', async () => {
  attendanceSpy.copyRequestSetting.and.returnValue(of(undefined));
  component.at0026SICopyTargetMonth = '202607';
  component.at0026SICopyTargetJobTypeIds = ['J0001'];
  await component.onCopySubmit();
  expect(attendanceSpy.copyRequestSetting).toHaveBeenCalledWith(jasmine.objectContaining({
    targetMonth: '202607',
    targetJobTypes: ['J0001'],
  }));
});
```

### Confirm cancel

```typescript
it('onCopySubmit does not call API when confirm is cancelled', async () => {
  dialogSpy.showMessageDetail.and.returnValue(of({ isOk: () => false }));
  await component.onCopySubmit();
  expect(attendanceSpy.copyRequestSetting).not.toHaveBeenCalled();
});
```

### Error handling

```typescript
it('shows parse error popup when import returns validation errors', async () => {
  attendanceSpy.importRequestSettingCsv.and.returnValue(
    throwError(() => ({
      error: { successCount: 0, errors: [{ lineNumber: 1, message: 'err' }] },
    })),
  );
  await component.onImportSubmit();
  expect(dialogSpy.showError).toHaveBeenCalled(); // hoặc handler parse riêng
});
```

### Business rule / options builder

```typescript
it('openCopyModal builds future month options without past months', () => {
  component.at0026MonthSelected = '202606';
  component.openCopyModal();
  expect(component.at0026SIFutureMonthOptions.every(o => o.value >= '202607')).toBeTrue();
});
```

### Spy FileSaver / Helper download

```typescript
import * as FileSaver from 'file-saver';

saveAsSpy = spyOn(FileSaver, 'saveAs').and.stub();
helperSpy.downloadFileTextByContent.and.stub();
```

---

## Đặt tên test

Format: `it('<handler> <expected behavior> [<condition>]')`

Ví dụ tốt:
- `siOpenImportModal resets import target month to monthNow on each open`
- `validateAt0026ImportFileSelection rejects files over 10MB`
- `formatPaidLeaveUsageDisplay zero-pads minutes under 10`

Tránh: `it('should work')`, `it('test submit')`.

---

## Checklist test theo ticket (tối thiểu)

Rút từ AT0026 §8 và AT0001 §4.7:

**Util / validation**
1. Map API null/undefined → null hoặc default
2. Map camelCase + snake_case (nếu áp dụng)
3. Format display (date, time pad, JP suffix `日`, tilde `～`)
4. Validate file: none, empty, wrong type, over size, multiple files
5. Parse error body: HttpError wrapper, plain body, empty errors

**Component**
6. Dropdown/modal open → đúng flag state
7. Close / Cancel / X → không gọi API
8. Build month options — Copy vs Import (future-only vs current+future)
9. Multi-select label join `、`
10. validateForm false → không submit
11. Submit happy path → đúng service method + payload
12. Confirm OK → loading + API; Cancel → no API
13. API error → đúng popup/toast message key
14. Success → toast + close modal + reload (nếu spec)

**Getter / eligibility (AT0001 style)**
15. `reasonRemains` rỗng → ẩn cả khối / tab không eligible
16. `paidLeaveUsageSummary` null → chỉ tab còn lại

---

## Chạy test

```bash
# Một file
ng test --include='**/at0026-import-validation.spec.ts'

# Cả màn
ng test --include='**/at0026/**'

# Watch (dev)
ng test --include='**/at0026/**' --watch
```

Karma config project: `drjoy` / `prjoy` — dùng config mặc định repo.

---

## Anti-patterns

| Tránh | Lý do |
|-------|-------|
| Test `should be created` duy nhất | Không cover behavior |
| Test toàn bộ template DOM | Fragile, tốn maintenance |
| Mock quá nhiều layer | Test không reflect thực tế |
| Hardcode string thay vì i18n key | Spec AT0026 assert key validation trả về |
| Duplicate logic test trong component + util | Test util một lần; component chỉ integration |

---

## Tham chiếu file trong repo

| File | Nội dung học |
|------|--------------|
| `src/app/pages/at/at0026/at0026.component.spec.ts` | Full TestBed, stub, modal/submit tests |
| `src/app/pages/at/at0026/at0026-import-validation.spec.ts` | Pure validation/error parse |
| `src/app/pages/at/at0001/at0001-leave-format.util.spec.ts` | Map + format display |
| `docs/plans/AT0026_setting_import_feature.md` §8 | Numbered test plan |
| `docs/plans/AT0001_paid_leave_usage_summary.md` §4.7 | Eligibility test cases |
