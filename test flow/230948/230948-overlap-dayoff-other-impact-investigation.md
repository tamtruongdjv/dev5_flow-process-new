# Impact Investigation — #230948 Overlap 休暇申請 ↔ その他申請

| Mục | Nội dung |
|-----|----------|
| Ticket | #230948 |
| Screen / Module | AT0026, AT0024, AT0022 |
| Repo chính | protobuf, service-attendance, service-web-front |
| Loại thay đổi | proto + service + api |
| Risk | **Medium** |
| Ngày phân tích | 2026-09-16 |
| Branch | — |
| Plan ref | `cursor-docs/230948-overlap-dayoff-other-implementation-plan.md` (Rev 1) |

---

## Bối cảnh

Ticket bổ sung checkbox `休暇申請と重複時申請不可` trên AT0026 (per RC_OTHER reason) và validation overlap hai chiều giữa RC_DAYOFF ↔ RC_OTHER khi create (AT0024) và approve (AT0022).

Entry points chính:

- [DayOffRequestService.java](C:/2025/drjoy-services/service-attendance/src/main/java/jp/drjoy/backend/attendance/service/DayOffRequestService.java) — `createDayOffRequestV3` / `validateListDayOffRequest` / `validateRequestTimeDayOff`
- [RequestSettingService.java](C:/2025/drjoy-services/service-attendance/src/main/java/jp/drjoy/backend/attendance/service/RequestSettingService.java) — `putRequestSetting`, `getReasonRemarkById`, approve `checkDuplicateDayOffRequestNotAllDay`
- [AT0026Controller.java](C:/2025/drjoy-services/service-web-front/src/main/java/jp/drjoy/service/web/api/controller/attendance/AT0026Controller.java) — settings + remark API

Leave-leave overlap **đã có** (`AT0024_E003`, `AT0022_E016`). Cross-type **chưa có**.

---

## Phạm vi đã xác nhận

**In scope (backend):** config field trên `request_reasons`, remark API + CSV, create/approve validation, error codes, unit tests.

**Out of scope:** FE `web-drjoy`, batch/recovery/shift/calendar (no callers found), hard-code Hokkaido.

---

## Luồng xử lý hiện tại

```mermaid
flowchart TD
    AT26[AT0026 remark API] --> RR[(request_reasons)]
    AT24[AT0024 createDayOffRequestV3] --> DOS[DayOffRequestService]
    DOS --> VAL[validateListDayOffRequest]
    VAL -->|RC_DAYOFF only| OVL[validateRequestTimeDayOff RC_DAYOFF query]
    AT22[AT0022 approve] --> RSS[RequestSettingService]
    RSS --> DUP[checkDuplicateDayOffRequestNotAllDay RC_DAYOFF only]
```

---

## Logic hiện tại vs spec mới

| Tham niên / Tình huống | Hiện tại (code) | Spec mới | Cần sửa? |
|------------------------|-----------------|----------|----------|
| RC_OTHER create overlap | `validateListDayOffRequest` skip RC_OTHER (`DayOffRequestService.java:1531-1571`) | Chặn khi flag ON | **Có** |
| RC_DAYOFF create vs その他 | Query chỉ RC_DAYOFF (`1877-1901`) | Chặn khi その他 flag ON | **Có** |
| Approve overlap | `getRequestsNotAllDayApproved` RC_DAYOFF only (`RequestSettingService.java:10211-10214`) | Cross-type | **Có** |
| Config checkbox RC_OTHER | Không có field | Per reason AT0026 | **Có** |
| `requireAttachment` pattern | `ATReasonRemark` + remark API (`attendance.proto:8718`, `RequestSettingService.java:7097-7102`) | New flag **same path** | **Có** (Rev 1) |

**Case giữ nguyên:** Leave-leave overlap (`AT0024_E003`, `AT0022_E016`) — regression test bắt buộc.

---

## Giải pháp đề xuất

### 1. Config wire path (Rev 1 — thay RequestItem)

RC_OTHER `requireAttachment` **không** đi qua `ATListRequestSetting.RequestItem`; dùng **`ATReasonRemark`** + `GET/PUT /dr/at/setting/remark`.

```java
// RequestReasons — new field
private boolean notAllowOverlapWithDayOff; // default false

// ATReasonRemark proto — field 12
bool not_allow_overlap_with_day_off = 12;

// applyReasonRemarkFields — persist
reason.setNotAllowOverlapWithDayOff(reasonRemark.getNotAllowOverlapWithDayOff());
```

CSV import/export + copy-by-job-type parity với `requireAttachment` (`ImportRequestReasonsService`, `CopyRequestSettingsContextLoader`).

### 2. Create validation

```java
// RC_OTHER + flag ON
if (reasonType == RC_OTHER && setting.isNotAllowOverlapWithDayOff()) {
    validateTimePeriodRequired(request); // → AT0024_E062
    List<DayOffRequests> dayOffs = findRequestsForValidate(..., RC_DAYOFF, ...);
    if (hasCrossTypeOverlap(newRequest, dayOffs)) return error AT0024_E021;
}

// RC_DAYOFF create
List<DayOffRequests> othersWithFlag = findRcOtherWithOverlapFlagEnabled(...);
if (hasCrossTypeOverlap(newDayOff, othersWithFlag)) return error AT0024_E021;
```

Reuse `DayOffStaffWorkingService.checkDuplicatedTime` / `DatesUtils.checkOverLap` — không duplicate algorithm.

### 3. Approve validation

Extend `checkDuplicateDayOffRequestNotAllDay` + DB query để include RC_OTHER (flag ON) ↔ RC_DAYOFF. Reuse `dayOffRequestOverlap` + new code **`AT0022_E045`**.

### 4. Error codes (Rev 1 — không dùng E018/E019/E041)

| Code | Purpose | Note |
|------|---------|------|
| `AT0024_E021` | Create overlap 休暇↔その他 | E018/E019 **đã dùng** (transfer flow) |
| `AT0024_E062` | その他 flag ON thiếu time | Slot trống |
| `AT0022_E045` | Approve overlap cross-type | E041 **đã dùng** (LogRequestService) |

**Lưu ý thiết kế:**

1. Proto add field = backward compatible (default false).
2. Batch load `request_reasons` by reasonId — no query in loop on approve.
3. Deploy: **protobuf → service-attendance → service-web-front**.

---

## File cần sửa

| File | Thay đổi |
|------|----------|
| `protobuf/proto/attendance.proto` | `ATReasonRemark` field 12; optional `ATImportRequestSettingsItem` |
| `service-attendance/.../RequestReasons.java` | New boolean field |
| `service-attendance/.../RequestSettingService.java` | remark GET/PUT, approve overlap, copy |
| `service-attendance/.../DayOffRequestService.java` | RC_OTHER + cross-type create validation |
| `service-attendance/.../RequestSettingsCsvWriterService.java` | CSV column |
| `service-attendance/.../ImportRequestReasonsService.java` | CSV import |
| `service-attendance/.../CopyRequestSettingsContextLoader.java` | Copy field list |
| `service-attendance/.../AttendanceConstant.java` | AT0024_E021, AT0024_E062 |
| `service-web-front/.../ReasonRemark.java` | DTO field |
| `service-web-front/.../AttendanceService.java` | remark mapping + error messages |
| `service-web-front/.../AttendanceConstants.java` | JP messages AT0024_E021, AT0022_E045 |
| `service-web-front/.../CreateDayOffResponse.java` | Map new create errors |
| `service-web-front/.../AcceptOrRejectResponse.java` | Map approve error |

---

## Unit tests cần thêm

- **Regression:** leave-leave overlap unchanged (`AT0024_E003`, `AT0022_E016`)
- **T-new:** remark round-trip `notAllowOverlapWithDayOff`
- **T-new:** create cross-type T3–T7 (plan §7)
- **T-new:** approve cross-type T8–T10
- **CSV:** export/import column あり/なし

---

## Không cần sửa

- **service-batch / service-recovery / service-shift / service-calendar** — grep không có caller overlap/settings liên quan
- **Payroll / OfficePrefix Hokkaido** — config per-office
- **FE web-drjoy** — ticket riêng; consume remark API field mới

---

## 3. Phạm vi ảnh hưởng

### API bị ảnh hưởng

| Type | API (endpoint) | 備考/Ghi chú |
|------|----------------|--------------|
| REST | `GET/PUT /dr/at/setting/remark` | Thêm field response/request |
| REST | `PUT/GET /dr/at/setting/request_settings` | Không đổi RequestItem (Rev 1) |
| REST | `POST /v4/dr/at/request/day_off_request` | Error code mới khi overlap |
| REST | AT0022 accept/reject | `dayOffRequestOverlap` + AT0022_E045 |
| gRPC | `getReasonRemark` / `putReasonRemark` | ATReasonRemark field mới |
| gRPC | `createDayOffRequestV3` | Validation logic |

### Chức năng liên quan

| Chức năng | Ghi chú test |
|-----------|--------------|
| AT0026 RC_OTHER settings | Remark API + CSV round-trip |
| AT0024 その他 submit | Flag ON: time required + overlap block |
| AT0024 休暇 submit | Block khi その他 flag ON overlap |
| AT0022 approve batch | Cross-type overlap block |
| Leave-leave overlap | Regression — không đổi behavior |

### Job / Batch / Recovery

| JobType | JobName | Logic |
|---------|---------|-------|
| — | — | Không ảnh hưởng |

### DB / Collection

| Collection | Ghi chú |
|------------|---------|
| `request_reasons` | Field mới `notAllowOverlapWithDayOff` (default false) — additive, không migration |

---

## Plan revision summary (Rev 1)

| Delta | Approved plan v1 | Rev 1 |
|-------|------------------|-------|
| Config wire | `RequestItem` proto | **`ATReasonRemark`** (match `requireAttachment` RC_OTHER) |
| Error codes | E018/E019/E041 | **E021/E062/E045** (slots taken) |
| Extra files | — | Import/copy/remark DTOs |

Scope In/Out và validation phases **không đổi**. Cần **approve plan Rev 1** trước implement.
