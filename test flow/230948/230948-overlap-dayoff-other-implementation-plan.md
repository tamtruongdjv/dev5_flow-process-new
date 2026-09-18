# Implementation Plan: AT0026 — Overlap validation 休暇申請 ↔ その他申請

| Mục | Nội dung |
|-----|----------|
| Ticket | #230948 |
| Source | `backend-cursor-rules/docs/tickets/230948/requirement.md` |
| Screens | AT0026 (settings), AT0024 (submit), AT0022 (approve) |
| Repo chính | `protobuf`, `service-attendance`, `service-web-front` |
| Ticket type | Dev thường — config + validation |
| Handoff status | Handoff (spec đầy đủ, không có BA-ONLY / Q&A treo) |
| Risk | **Medium** — cross-type overlap ảnh hưởng create + approve path; proto field mới |
| Created | 2026-09-16 |
| Status | **Rev 1** — post impact analysis; chưa implement |
| Impact report | `cursor-docs/230948-overlap-dayoff-other-impact-investigation.md` |

---

## 0. Hiểu nhanh / Assumptions

### Mục tiêu
Bổ sung checkbox `休暇申請と重複時申請不可` trên AT0026 (per RC_OTHER reason). Khi ON: bắt buộc nhập Start/End time cho その他; chặn overlap hai chiều giữa 休暇申請 (RC_DAYOFF) và その他 (RC_OTHER) khi **tạo** (AT0024) và **approve** (AT0022). Config per-office qua `request_reasons` — không hard-code Hokkaido.

### Assumptions
1. Default checkbox = **OFF** (theo spec).
2. Overlap logic **reuse** `DayOffStaffWorkingService.checkDuplicatedTime()` / `DatesUtils.checkOverLap` — cùng rule all-day / half-day / time-period như leave-leave hiện tại.
3. Error popup **tương tự** leave-leave — thêm error code mới (JP message BA cung cấp sau); không reuse `AT0024_E003` / `AT0022_E016` để tránh nhầm message.
4. Field Java/proto đề xuất: `notAllowOverlapWithDayOff` (label JP: `休暇申請と重複時申請不可`).
5. Deploy order: **protobuf → service-attendance → service-web-front** (FE `web-drjoy` ticket riêng).
6. **Rev 1:** Config wire path = **`ATReasonRemark`** + remark API (giống `requireAttachment` RC_OTHER) — **không** qua `ATListRequestSetting.RequestItem`.
7. **Rev 1:** Error codes = `AT0024_E021` (overlap create), `AT0024_E062` (missing time), `AT0022_E045` (approve overlap) — E018/E019/E041 đã dùng.

### Open questions — resolved / waived

| # | Câu hỏi | Severity | Kết quả |
|---|---------|----------|---------|
| 1 | FE (`web-drjoy`) in scope? | Blocking | **Resolved:** FE riêng — Out of scope; backend expose API/proto field |
| 2 | Approve flow AT0022? | Blocking | **Resolved:** Có — extend approve overlap như leave-leave |
| 3 | Checkbox per reason hay global? | Blocking | **Resolved:** Per RC_OTHER reason — giống `requireAttachment` / `requireComment` |

### Blockers / Chưa chốt
Không có.

### REQ không cần sửa code
Không có.

---

## 1. Phạm vi

### In scope
- Thêm field config `notAllowOverlapWithDayOff` trên `RequestReasons` (RC_OTHER only) + proto `ATReasonRemark` + web-front `ReasonRemark`
- AT0026 remark API: `GET/PUT /dr/at/setting/remark` expose field (pattern `requireAttachment`)
- CSV export/import RC_OTHER: thêm cột tương ứng (mirror `requireAttachment`)
- **Case 1:** Tạo その他 (flag ON) overlap 休暇 đã có → chặn + error code (AT0024)
- **Case 2:** Tạo 休暇 overlap その他 (flag ON) đã có → chặn + error code (AT0024)
- **Case 3:** Approve その他 (flag ON) overlap 休暇 → chặn (AT0022)
- **Case 4:** Approve 休暇 overlap その他 (flag ON) → chặn (AT0022)
- Flag ON → bắt buộc time period khi submit その他 (validation trước overlap check)
- Unit tests backend cho config persist + overlap logic (create + approve)

### Out of scope
- **FE `web-drjoy`:** checkbox UI AT0026, popup AT0024/AT0022 — ticket FE riêng (consume API field mới)
- Hard-code Hokkaido / `OfficePrefix` — config per-office
- Overlap với RC_OVERTIME, RC_WATCH, RC_DAYOFF_WORKING, …
- Mobile app (trừ khi dùng chung gRPC — chỉ wire field nếu mobile đọc settings; không validate UI)

**Scope control:** Mọi thay đổi trace về bullets In scope trên.

### Definition of Done

Ticket **Done** (backend) khi:

- [ ] Field `notAllowOverlapWithDayOff` persist/read qua AT0026 GET/PUT + CSV import/export (RC_OTHER)
- [ ] Create path (AT0024 → `DayOffRequestService`): bidirectional overlap khi flag ON
- [ ] Approve path (AT0022 → `RequestSettingService`): bidirectional overlap khi flag ON
- [ ] Flag ON → reject その他 thiếu Start/End time (error code riêng)
- [ ] Mọi REQ In scope có code evidence + ≥1 test
- [ ] `@requirement-verification` matrix ✅
- [ ] `@backend-test` pass hoặc triaged
- [ ] `@self-review` không Critical
- [ ] Không thay đổi ngoài In scope

### External inputs đã đọc
| File / link | Vai trò |
|-------------|---------|
| `backend-cursor-rules/docs/tickets/230948/requirement.md` | Spec chính |
| [Redmine #230948](https://redmine.famishare.jp/issues/230948) | Ticket reference |

---

## 2. REQ → Implementation mapping

| REQ | Screen | Priority | Delta (tóm tắt) | Loại thay đổi | Layer chính |
|-----|--------|----------|-----------------|---------------|-------------|
| REQ-1 | AT0026 | High | Checkbox `休暇申請と重複時申請不可` per RC_OTHER reason | Model + proto + API + CSV | protobuf, attendance, web-front |
| REQ-2 | AT0024 | High | Flag ON → require time + overlap check その他 vs 休暇 | Domain validation | service-attendance |
| REQ-3 | AT0024 + AT0022 | High | Bidirectional overlap (create + approve) | Domain validation | service-attendance, web-front (error mapping) |

### REQ-1 — AT0026 config checkbox
**Hiện tại (baseline):**
- RC_OTHER settings có `requireAttachment`, `requireComment`, `label`, `comment`, `allowCompensatoryRest` per reason (`RequestReasons.java`, `RequestSettingsCsvWriterService.java:452–462`)
- Proto `ATListRequestSetting.RequestItem` field 21 = `requireComment` — chưa có overlap flag

**Update (delta → tasks):**
- [ ] Thêm `notAllowOverlapWithDayOff` (default `false`) vào `RequestReasons`
- [ ] Proto: `ATReasonRemark` field 12 + `ATImportRequestSettingsItem` (CSV)
- [ ] `getReasonRemarkById` / `putReasonRemark` / `applyReasonRemarkFields`: map save/load
- [ ] Web-front: `ReasonRemark` + `AttendanceService` remark mapping
- [ ] CSV RC_OTHER: header + import/export (cột JP: `休暇申請と重複時申請不可`) via `RequestSettingsCsvWriterService` + `ImportRequestReasonsService`
- [ ] Copy-by-job-type: parity với `requireAttachment` (`CopyRequestSettingsContextLoader`, `CopyRemarkInfo`)

**Grep targets:** `requireAttachment`, `requireComment`, `putRequestSetting`, `processNonDayOffCsvWatchOtherDayOffWorkingPreOvertime`

### REQ-2 — Time constraint + overlap khi tạo その他
**Hiện tại:**
- `validateListDayOffRequest()` (`DayOffRequestService.java:1531–1571`) chỉ validate `RC_DAYOFF` / `RC_DAYOFF_WORKING`; RC_OTHER return success
- `validateRequestTimeDayOff()` query chỉ `RC_DAYOFF` (`DayOffRequestService.java:1877–1901`)
- `addInvalidDateSameDay()` route overlap vào leave list chỉ khi `reasonType == RC_DAYOFF` (`DayOffRequestService.java:1798–1801`)

**Update:**
- [ ] RC_OTHER + flag ON: validate bắt buộc `TIME_PERIOD` / `MINUTE_PERIOD` (Start/End) trước submit
- [ ] RC_OTHER + flag ON: query RC_DAYOFF requests trong range → overlap check (reuse `checkDuplicatedTime`)
- [ ] Error codes: `AT0024_E021` (overlap), `AT0024_E062` (missing time) + message placeholder (BA JP sau)

### REQ-3 — Bidirectional + approve
**Hiện tại:**
- Approve overlap leave-leave: `RequestSettingService.checkDuplicateDayOffRequestNotAllDay()` (`RequestSettingService.java:10127–10263`)
- DB query approved chỉ `RC_DAYOFF` (`RequestSettingService.java:10211–10214`)

**Update:**
- [ ] RC_DAYOFF create/approve: thêm query RC_OTHER có `notAllowOverlapWithDayOff=true` (filter by `requestReasonId` → `request_reasons`)
- [ ] RC_OTHER create/approve (flag ON): query RC_DAYOFF + cross-type overlap
- [ ] Approve response: reuse `dayOffRequestOverlap` + error code `AT0022_E045`
- [ ] Web-front: map error code → JP message trong `AttendanceConstants`

---

## 3. Luồng xử lý

```mermaid
flowchart LR
  AT0026[AT0026 Settings] --> WF[service-web-front]
  AT0024[AT0024 Submit] --> WF
  AT0022[AT0022 Approve] --> WF
  WF --> GRPC[service-attendance gRPC]
  GRPC --> RR[(request_reasons)]
  GRPC --> REQ[(requests)]
```

**Create (AT0024):**
1. User submit → web-front → `createDayOffRequestV3` gRPC
2. `DayOffRequestService.validateListDayOffRequest` → branch theo `RC_DAYOFF` / `RC_OTHER`
3. Nếu cross-type overlap + flag ON → return error → popup (FE)

**Approve (AT0022):**
1. Accept batch → `RequestSettingService` approve validation
2. Extend `checkDuplicateDayOffRequestNotAllDay` cross-type
3. Populate `dayOffRequestOverlap` → AT0022 response

---

## 4. Logic hiện tại vs spec mới

| # | Tình huống | Hiện tại (code) | Spec mới | Cần sửa? |
|---|------------|-----------------|----------|----------|
| 1 | 休暇 ↔ 休暇 overlap create | `validateRequestTimeDayOff` + `AT0024_E003` | Giữ nguyên | Không |
| 2 | その他 ↔ 休暇 overlap create | Không check (`validateListDayOffRequest` skip RC_OTHER) | Chặn khi flag ON | **Có** |
| 3 | 休暇 create, その他 (flag ON) exists | Query chỉ RC_DAYOFF | Chặn | **Có** |
| 4 | Approve leave-leave overlap | `checkDuplicateDayOffRequestNotAllDay` RC_DAYOFF only | Giữ + mở rộng | **Có** |
| 5 | Approve cross-type | Không | Chặn khi flag ON | **Có** |
| 6 | Flag OFF + overlap | Không check | Cho phép (test case 3, 5) | Verify |
| 7 | Flag ON + その他 không nhập time | Không validate | Error bắt buộc time | **Có** |
| 8 | Checkbox AT0026 | Không có field | Per RC_OTHER reason | **Có** |

---

## 5. Phase overview

```mermaid
flowchart LR
  P1[Phase 1 Proto + Model] --> P2[Phase 2 AT0026 API]
  P2 --> P3[Phase 3 Create validation]
  P3 --> P4[Phase 4 Approve validation]
  P4 --> P5[Phase 5 Tests]
```

| Phase | Scope | Risk | Mergeable độc lập? |
|-------|-------|------|--------------------|
| 1 | Proto + `RequestReasons` field | Thấp | Có (backward compatible default false) |
| 2 | AT0026 GET/PUT + CSV + web-front DTO | Thấp | Phụ thuộc Phase 1 |
| 3 | AT0024 create overlap + time required | **Cao** | Phụ thuộc Phase 1 |
| 4 | AT0022 approve overlap | **Cao** | Phụ thuộc Phase 3 logic |
| 5 | Unit tests | Trung bình | Phụ thuộc Phase 3–4 |

---

## Phase 1 — Proto + Domain model

### 1.1 Proto (`protobuf/proto/attendance.proto`)
- [x] `ATReasonRemark`: `bool not_allow_overlap_with_day_off = 12;`
- [x] `ATImportRequestSettingsItem`: field cho CSV import (mirror `requireAttachment`)
- [x] Regenerate Java stubs

### 1.2 Domain (`service-attendance`)
- [x] `RequestReasons`: `private boolean notAllowOverlapWithDayOff;` (default false)
- [x] Map trong `getReasonRemarkById` / `applyReasonRemarkFields` / `putReasonRemark`

### Deliverable Phase 1
Proto compile OK; field persist default `false` không breaking existing offices.

---

## Phase 2 — AT0026 remark API + CSV

### 2.1 Backend `RequestSettingService`
- [x] `getReasonRemarkById` / `putReasonRemark`: read/write field qua `ATReasonRemark` (Phase 1)
- [x] `applyReasonRemarkFields`: persist to `RequestReasons` (Phase 1)
- [x] Copy-by-job-type / import parity

### 2.2 CSV (`RequestSettingsCsvWriterService` + `ImportRequestReasonsService`)
- [x] RC_OTHER export: cột `休暇申請と重複時申請不可` sau `ファイル添付必須`
- [x] Import: parse あり/なし → boolean; `RequestReasonsRepositoryImpl` allowlist

### 2.3 Web-front
- [x] `ReasonRemark`: field mới
- [x] `AttendanceService.getRemarkByRequestReason` / `putReasonRemark` mapping
- [x] `AT0026Controller` remark endpoints (no change — DTO carries field)

### Deliverable Phase 2
GET/PUT `/dr/at/setting/request_settings` trả/nhận field; CSV round-trip.

---

## Phase 3 — Create validation (AT0024)

### 3.1 RC_OTHER submit path
- [x] Extend `validateListDayOffRequest()` — branch `RC_OTHER` khi flag ON
- [x] Time required validator (reject ALL_DAY / missing start-end)
- [x] `validateOtherRequestOverlapWithDayOff` — query RC_DAYOFF + `checkRequestDate` → `AT0024_E021`

### 3.2 RC_DAYOFF submit path
- [x] Extend `validateRequestTimeDayOff()` via `validateDayOffOverlapWithFlaggedOther`
  - Query RC_OTHER + filter `notAllowOverlapWithDayOff` (batch `request_reasons`)
  - Cross-type overlap → `AT0024_E021`

### 3.3 Error codes
- [x] `AttendanceConstant.AT0024_E021` — overlap 休暇 ↔ その他 (create)
- [x] `AttendanceConstant.AT0024_E063` — その他 flag ON thiếu time (E062 đã dùng)
- [ ] Web-front JP messages (placeholder — constants E021/E063 đã có)

### Deliverable Phase 3
Test matrix cases 1–5 (create path) pass ở backend layer.

---

## Phase 4 — Approve validation (AT0022)

### 4.1 Extend approve duplicate check
- [x] `getApprovedRequestsForOverlapCheck()`: RC_DAYOFF + flagged RC_OTHER approved (flag ON)
- [x] `findOverlapOnApprove()` + `shouldCompareOverlapOnApprove()`: cross-type RC_DAYOFF ↔ flagged RC_OTHER
- [x] Khi approve RC_OTHER (flag ON): `checkValidateFlaggedOtherRequestWhenApproved`
- [x] Khi approve RC_DAYOFF: batch + DB overlap via expanded candidates

### 4.2 Response
- [x] `dayOffRequestCrossTypeOverlap` → `AT0022_E046` (E045 đã dùng revoked-fund)
- [x] Web-front `AcceptOrRejectResponse` + `MSG_AT0022_E046` (placeholder JP)

### Deliverable Phase 4
Approve path block overlap tương đương create.

---

## Phase 5 — Tests

Xem §7 test matrix.

---

## 6. File cần sửa (dự kiến)

| File | Thay đổi | REQ |
|------|----------|-----|
| `protobuf/proto/attendance.proto` | `ATReasonRemark` + import item field | 1 |
| `service-attendance/.../RequestReasons.java` | New boolean field + mapping | 1 |
| `service-attendance/.../RequestSettingService.java` | remark API + approve cross-type overlap | 1, 3, 4 |
| `service-attendance/.../DayOffRequestService.java` | RC_OTHER validation + cross-type create | 2, 3 |
| `service-attendance/.../RequestsRepository.java` | Query helper (nếu cần filter RC_OTHER + reasonIds) | 3, 4 |
| `service-attendance/.../RequestSettingsCsvWriterService.java` | CSV column | 1 |
| `service-attendance/.../ImportRequestReasonsService.java` | CSV import | 1 |
| `service-attendance/.../CopyRequestSettingsContextLoader.java` | Copy field | 1 |
| `service-attendance/.../AttendanceConstant.java` | Error codes AT0024_E021/E062, AT0022_E045 | 2, 3, 4 |
| `service-web-front/.../ReasonRemark.java` | API field | 1 |
| `service-web-front/.../AttendanceService.java` | remark mapping + error messages | 1, 3 |
| `service-web-front/.../AttendanceConstants.java` | JP messages | 3, 4 |

---

## 7. Unit / integration tests

| ID | Scenario | REQ | Layer |
|----|----------|-----|-------|
| T1 | PUT remark RC_OTHER `notAllowOverlapWithDayOff=true` → persist + GET round-trip | 1 | attendance + web-front |
| T2 | CSV export/import field あり/なし | 1 | attendance |
| T3 | Create その他 (flag ON) overlap 休暇 → `AT0024_E021` | 2, 3 | DayOffRequestServiceTest |
| T4 | Create その他 (flag ON) non-overlap → success | 2 | DayOffRequestServiceTest |
| T5 | Create その他 (flag OFF) overlap → success | 2 | DayOffRequestServiceTest |
| T6 | Create 休暇 overlap その他 (flag ON) → blocked | 3 | DayOffRequestServiceTest |
| T7 | Create その他 (flag ON) missing time → error | 2 | DayOffRequestServiceTest |
| T8 | Approve 休暇 overlap その他 (flag ON) → blocked | 3, 4 | RequestSettingServiceTest |
| T9 | Approve その他 (flag ON) overlap 休暇 → blocked | 3, 4 | RequestSettingServiceTest |
| T10 | Approve flag OFF overlap → success | 3 | RequestSettingServiceTest |

### Không viết test cứng cho
- FE popup UI (`web-drjoy` out of scope)
- JP message exact wording (placeholder until BA)

---

## 8. Rollback / Risk notes

- Proto field default `false` → backward compatible; rollback = revert deploy, existing data unaffected.
- Cross-type overlap logic sensitive — **reuse** existing half-day/all-day helpers; không duplicate algorithm.
- Approve batch: đảm bảo performance — batch load `request_reasons` by reasonIds, không query in loop.
- Regression: leave-leave overlap (AT0024_E003 / AT0022_E016) must remain unchanged — include regression tests.

---

## 9. Checklist trước khi code

```
- [x] Đã đọc requirement.md
- [x] Clarification gate passed — §0 resolved
- [x] Không có ## BA-ONLY
- [ ] User approve plan Rev 1
- [x] @code-impact-analysis — `cursor-docs/230948-overlap-dayoff-other-impact-investigation.md`
```
