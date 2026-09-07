# AT0026 ● Setting「休暇申請と重複時申請不可」— chặn request その他 trùng giờ với request nghỉ

| Mục | Nội dung |
|-----|----------|
| Ticket | #230948 |
| Screen / Module | AT0026 (setting) · AT0024E (その他申請) · AT0024B / AT0024F (休暇申請) |
| Repo chính | protobuf, service-attendance, service-web-front, web-drjoy, service-batch |
| Loại thay đổi | proto + service + api + data + job |
| Risk | **High** |
| Ngày phân tích | 2026-09-07 |
| Branch | — (chưa tạo) |

---

## Bối cảnh

Ticket thêm 1 setting mới ở AT0026 tab 「その他」. Khi ON, request その他 bắt buộc nhập thời gian và bị chặn nếu trùng giờ với request nghỉ; chiều ngược lại request nghỉ cũng bị chặn.

Điểm vào chính của luồng validate trùng thời gian:

- `service-attendance/.../service/DayOffRequestService.java` — `validateRequestTimeDayOff()` (dòng 1852) → `checkRequestDate()` (dòng 1597) → `addInvalidDateSameDay()` (dòng 1692) → `handleInvalidDayOffDataResult()` (dòng 1667)
- `service-attendance/.../domain/repository/RequestsRepository.java:357` — `findRequestsForValidate()` query request đã có để so trùng
- `service-attendance/.../domain/model/RequestReasons.java` — document Mongo lưu setting theo từng lý do request (nơi chứa `requireComment` dòng 68)
- `web-drjoy/.../pages/at/at0024/at0024.component.ts:3994` — map error code → popup
- `web-drjoy/.../pages/at/at0026/at0026.component.ts` — MH setting, tab 「その他」 = `RC_OTHER`, typeGroup B

Toàn bộ AT0024B/C/D/E/F dùng **cùng một component FE** (`at0024.component.ts`) và **cùng một API** `POST /v4/dr/at/request/day_off_request` (`service-web-front/.../controller/attendance/AT0024Controller.java:78`) — chỉ khác `requestReasonType`.

---

## Phạm vi đã xác nhận

**In scope**

- Thêm field setting mới vào `RequestReasons` + proto `ATListRequestSetting.RequestItem` / `ATRequestSettingResponse.ATDayOffRequestReasonType` / `RequestReasonItem`
- AT0026: UI checkbox + get/put setting (`PUT /dr/at/setting/request_settings`, `GET /dr/at/setting/request_dayoff_ot_watch_by_type`)
- `DayOffRequestService.validateRequestTimeDayOff()` — mở rộng `listRequestReasonType` theo 2 chiều
- AT0024E: bắt buộc nhập thời gian khi setting ON
- Error code + message mới cho chiều 休暇申請 → その他

**Out of scope (chờ chốt Q&A ở `requirements.md`)**

- AT0022 承認 (Q5) · Mobile AP9005 (Q7) · Dữ liệu đã trùng sẵn trước khi bật setting (Q6)
- `RC_DAYOFF_WORKING` (休日出勤), `RC_OVERTIME`/`RC_RESEARCH` (残業・研鑽) — ngoài yêu cầu ticket

---

## Luồng xử lý hiện tại

```mermaid
flowchart TD
    FE["AT0024B / AT0024E / AT0024F<br/>at0024.component.ts"] --> API["POST /v4/dr/at/request/day_off_request<br/>AT0024Controller"]
    API --> SVC["DayOffRequestService<br/>validateRequestTimeDayOff()"]
    SVC --> LIST["listRequestReasonType = [RC_DAYOFF]<br/>← CHỈ có RC_DAYOFF"]
    LIST --> REPO["RequestsRepository<br/>findRequestsForValidate()"]
    REPO --> CHK["checkRequestDate()<br/>addInvalidDateSameDay()"]
    CHK --> ERR["AT0024_E003"]
    ERR --> POPUP["popup ERROR_SAME_DAY<br/>すでに休暇申請されているため、申請できません。"]
    SVC --> SAVE["Lưu Requests"]
```

---

## Logic hiện tại vs spec mới

Nguyên nhân gốc của việc その他 không bị chặn nằm ở 1 dòng — danh sách loại request đưa vào so trùng chỉ có `RC_DAYOFF`:

```java
// DayOffRequestService.java:1856
private ATCreateDayOffRequestReponse validateRequestTimeDayOff(...) {
    List<AttendanceRequestReasonCategories> listRequestReasonType =
            new ArrayList<>(Collections.singletonList(RC_DAYOFF));
    ...
    List<DayOffRequests> dbRequestsList = requestsRepository.findRequestsForValidate(
            request.getOfficeUserId(), listRequestReasonType,
            Arrays.asList(RequestStatus.RS_ACCEPTED, RequestStatus.RS_NEW, RequestStatus.RS_NONE),
            startDateRequest, endDateRequest);
```

| Tình huống | Hiện tại | Spec mới |
|------------|----------|----------|
| Tạo 休暇申請, đã có 休暇申請 trùng giờ | Chặn — `AT0024_E003` | Giữ nguyên |
| Tạo 休暇申請, đã có その他申請 trùng giờ | **Cho phép** (không nằm trong query) | Setting ON → chặn |
| Tạo その他申請, đã có 休暇申請 trùng giờ | **Cho phép** | Setting ON → chặn |
| Tạo その他申請 không nhập thời gian | Cho phép nếu setting đơn vị thời gian của lý do cho phép 終日/半日 | Setting ON → bắt buộc nhập thời gian |
| Setting OFF | — | Toàn bộ giữ nguyên hành vi hiện tại |

**Đã verify:** query `findRequestsForValidate` (`RequestsRepository.java:354-360`) filter `requestReasonType: {$in: ?1}` — mở rộng list là đủ để lấy thêm request その他, không cần đổi query.

**Chưa verify được:** `docs/specs/at0026.md` không tồn tại trong repo spec (`spec-attendance/` chỉ có `at0024b-休暇申請-spec.md`, `at0024b-batch-spec.md`, `at0045-プリセット-spec.md`) → hiện trạng AT0026 lấy hoàn toàn từ code.

---

## Giải pháp đề xuất

**1. Data + proto (nền cho mọi tầng)**

Thêm 1 flag boolean vào document `RequestReasons` (đề xuất tên `blockWhenOverlapDayOffRequest`), default `false`. Thêm field tương ứng vào 4 message proto đang mang `requireComment` (cùng pattern, an toàn: chỉ **thêm** field number mới, không rename/delete → non-breaking).

**2. BE validate — 2 chiều**

```java
// Pseudo-code — DayOffRequestService.validateRequestTimeDayOff()
List<AttendanceRequestReasonCategories> listRequestReasonType = new ArrayList<>();
listRequestReasonType.add(RC_DAYOFF);

boolean blockOverlap = requestReasonService
        .isBlockWhenOverlapDayOffRequest(request.getRequestReasonId());

if (request.getReasonType() == RC_OTHER && blockOverlap) {
    // Chiều 1: tạo その他 → so với 休暇 (RC_DAYOFF đã có trong list)
} else if (request.getReasonType() == RC_DAYOFF && anyRcOtherReasonHasFlagOn(officeId)) {
    // Chiều 2: tạo 休暇 → so thêm với その他
    listRequestReasonType.add(RC_OTHER);
    // LƯU Ý: sau khi query, phải lọc lại — chỉ giữ request その他 có lý do đang bật flag
}
// error code riêng cho chiều 2 để FE hiện đúng message
```

**Lưu ý thiết kế**

1. Chiều 2 (休暇 → その他) không thể quyết định bằng flag của chính request đang gửi — flag nằm ở **lý do その他**. Phải load setting của các lý do その他 trong tháng đó rồi lọc kết quả query, nếu không sẽ chặn cả những lý do その他 đang OFF.
2. **Không** đưa `RC_OTHER` vào `listRequestReasonType` một cách vô điều kiện — `validateRequestTimeDayOff()` là đường dùng chung cho AT0024B/C/D/E/F; thêm cứng sẽ gây regression cho 休日出勤 / 事前残業.
3. Dùng **error code mới** (vd. `AT0024_E0xx`) cho chiều 休暇 → その他, không tái dùng `AT0024_E003` — vì text popup 2 chiều khác nhau (Q3).
4. Setting đặt theo tháng: `RequestReasons` có field `month` → khi bật setting phải xác định áp dụng từ tháng nào (theo pattern hiện có của AT0026, xem `skipFutureMonthPropagation` trong proto `ATListRequestSetting`).

---

## File cần sửa

| File | Thay đổi |
|------|----------|
| `protobuf/proto/attendance.proto` (~3511, 3597, 8461, 12796) | Thêm field boolean mới vào `ATListRequestSetting.RequestItem`, `ATRequestSettingResponse.ATDayOffRequestReasonType`, `RequestReasonItem`, `ATImportRequestSettingsItem` |
| `service-attendance/.../domain/model/RequestReasons.java` | Thêm field flag, default `false` |
| `service-attendance/.../service/RequestSettingService.java` | Get/Put flag; propagation theo tháng |
| `service-attendance/.../service/DayOffRequestService.java:1852-1900` | Mở rộng `listRequestReasonType` 2 chiều + lọc theo lý do đang bật + error code mới |
| `service-attendance/.../utils/AttendanceConstant.java:342` | Thêm error code mới cho chiều 休暇 → その他 |
| `service-web-front/.../controller/attendance/AT0026Controller.java` | Pass-through flag ở `PUT /dr/at/setting/request_settings` + `GET .../request_dayoff_ot_watch_by_type` |
| `service-web-front/.../request/attendance/RequestSettingItem.java`, `response/attendance/RequestSettingResItem.java` | Thêm field |
| `service-web-front/.../validation/attendance/RequestSettingsImportRowValidator.java` | Validate cột mới trong CSV import setting |
| `web-drjoy/.../models/at/at0026-models.ts` | Thêm field vào `RequestSettingBinding` / `RequestSettingGet` / `RequestSettingPost` |
| `web-drjoy/.../pages/at/at0026/at0026.component.html` / `.ts` | Checkbox mới, chỉ hiện ở tab `RC_OTHER` |
| `web-drjoy/.../pages/at/at0026/at0026-import-template.ts` / `at0026-import-validation.ts` | Thêm cột mới vào template + validation CSV |
| `web-drjoy/.../pages/at/at0024/at0024.component.ts` (~3994) | Bắt buộc nhập thời gian khi ON; handle error code mới → popup |
| `web-drjoy/src/assets/i18n/ja.json` (~14758), `en.json` | Text label checkbox AT0026 + message popup chiều mới |

---

## Unit tests cần thêm

Trong `DayOffRequestServiceTest` (+ `RequestSettingServiceTest`, `AT0026ControllerTest` ở service-web-front):

- **Regression:** setting OFF → tạo その他 trùng giờ với 休暇 vẫn thành công (hành vi cũ)
- **Regression:** setting OFF → tạo 休暇 trùng giờ với 休暇 vẫn trả `AT0024_E003`
- **Regression:** `RC_DAYOFF_WORKING` / `RC_OVERTIME` không bị ảnh hưởng khi flag ON
- **New — chiều 1:** setting ON → tạo その他 trùng giờ với 休暇 (request new) → chặn
- **New — chiều 1:** setting ON → tạo その他 trùng giờ với 休暇 (request approve) → chặn
- **New — chiều 2:** setting ON → tạo 休暇 trùng giờ với その他 → chặn, error code mới
- **New — lọc theo lý do:** 2 lý do その他, chỉ 1 lý do ON → tạo 休暇 trùng với lý do OFF → **không** chặn
- **New — bắt buộc thời gian:** setting ON, その他 không có thời gian → validate error
- **Edge:** trùng một phần (xuyên ngày / giờ chồng lấp một phần) → chặn
- **Edge:** kề nhau không chồng (kết thúc 12:00, bắt đầu 12:00) → **không** chặn

---

## Không cần sửa

- `RcOtherRequestService.java` — chỉ là helper phân loại request その他 cho timeline 代償休息, không tạo/validate request
- `service-recovery` — grep `RC_OTHER` / `RequestReasons` / `findRequestsForValidate`: chỉ có `RequestReasonService` đọc master để recovery data, không có logic validate trùng giờ
- AT0021 申請状況, AT0023 打刻修正・申請 — chỉ hiển thị danh sách / timeline
- K8s cronjob config — không đổi schedule
- `lib-*` — **không có trong workspace đã clone** → *not searchable*, chưa kết luận được ảnh hưởng

---

## Điểm ảnh hưởng ngoài ticket (cần BA/JP chốt)

**1. Batch import 出張システム連携 tạo request その他 không có giờ — `service-batch`**

`service-batch/.../service/attendance/ImportRcOtherRequestServiceImpl.java` import file 出張 và tạo request その他 với lý do có code cố định **`syuttyou-renkei`** (dòng 138). Cột 期間 của file chỉ có **ngày**, format `yyyy/mm/dd--yyyy/mm/dd` (dòng 148) — **không có giờ**.

→ Nếu bật setting cho lý do `syuttyou-renkei`, yêu cầu「bắt buộc nhập thời gian」**không thể thỏa mãn** từ đường import. Cần chốt: batch import có áp dụng check trùng không, hay lý do này bị loại khỏi setting.

**2. CSV import/export setting AT0026**

AT0026 có luồng export/import setting bằng CSV (`POST /dr/at/setting/export_request_settings_csv/v2`, `POST /dr/at/setting/request_settings/upload-csv`). Thêm 1 setting mới → phải thêm cột vào template CSV + validator 2 phía (FE `at0026-import-template.ts` / `at0026-import-validation.ts`, BE `RequestSettingsImportRowValidator.java`), nếu không thì setting mới không round-trip được qua CSV.

---

## 3. Phạm vi ảnh hưởng

### API bị ảnh hưởng

| Type | API (endpoint) | 備考/Ghi chú |
|------|----------------|--------------|
| PUT | `/dr/at/setting/request_settings` | Thêm field setting mới |
| GET | `/dr/at/setting/request_dayoff_ot_watch_by_type` | Trả thêm field setting mới |
| GET | `/dr/at/setting/request_reasons_light` | Kiểm tra có cần trả flag cho FE AT0024 hay không |
| POST | `/v4/dr/at/request/day_off_request` | Thêm error code mới; dùng chung AT0024B/C/D/E/F → **cần regression** |
| POST | `/dr/at/setting/export_request_settings_csv/v2` | Thêm cột mới |
| POST | `/dr/at/setting/request_settings/upload-csv` | Thêm cột mới + validate |
| PUT | `/dr/at/setting/copy_request_settings_by_job_type` | Copy setting theo jobtype phải copy cả flag mới |

### Chức năng liên quan

| Chức năng | Ghi chú test |
|-----------|--------------|
| AT0026 setting 申請種類 — tab その他 | Test ON/OFF, propagation theo tháng, copy theo jobtype |
| AT0026 import/export CSV setting | Round-trip cột mới |
| AT0024E その他申請 | Bắt buộc giờ + chặn khi trùng |
| AT0024B / AT0024F 休暇申請 | Chiều check ngược — **regression bắt buộc** |
| AT0024C 休日出勤申請, AT0024D 事前残業申請 | **Chỉ regression** — không được đổi hành vi |
| 代理申請 (AT0021 behalf) | Cùng API tạo request → test chặn |
| AT0022 承認 | Chờ chốt Q5 |
| AP9005 mobile | Chờ chốt Q7 |

### Job / Batch / Recovery

| JobType | JobName | Logic |
|---------|---------|-------|
| Batch | 出張システム連携 その他申請 import (`ImportRcOtherRequestService`) | Tạo request その他 không có giờ — xung đột với setting ON, chờ chốt |
| Recovery | — | Không có job liên quan (đã grep, không thấy) |

### DB / Collection

| Collection | Ghi chú |
|------------|---------|
| `RequestReasons` | **Thêm** 1 field boolean, default `false` — không đổi field cũ, không cần migration (document cũ đọc ra `false`) |
| `Requests` | Không đổi schema |
