# Reference — Cycle Time Report

## Trạng thái hiện tại (2026-08-27)

**Đã chạy thành công 1 lần với dữ liệu Redmine thật** (target version 260821, xem
`data/reports/260821-cycle-time.md` + `data/reports/260821-run.ps1` làm ví dụ tham chiếu) —
field mapping và status mapping bên dưới đã **xác nhận đúng qua chạy thật**, không còn là giả
định. Việc còn thiếu là **tự động hoá bước lấy dữ liệu** (hiện đang query tay qua MCP tool rồi
gõ tay vào script, chưa có hàm `Get-CycleTimeTicketsFromRedmine` thật sự gọi API) — xem TODO
cuối file.

Trạng thái lib tính toán:

- `scripts/lib/cycle-time-calc.ps1` — thư viện tính toán thuần, đã có unit test, dùng được ngay.
- `scripts/cycle-time-report.ps1` — layer trình bày, nhận input qua `-TicketsJsonPath` (file JSON
  theo schema bên dưới). Hàm `Get-CycleTimeTicketsFromRedmine` là placeholder `throw` — xem TODO
  trong file đó khi wiring Redmine thật.
- `data/sample/sample-tickets.json` — fixture demo, dùng để chạy thử/verify script.

## Schema input generic (`Tickets`)

Mảng object, mỗi ticket:

```json
{
  "id": 270162,
  "subject": "...",
  "tracker": "Bug",
  "assigned_to": "Chi Tester",
  "sprint": "260814",
  "status_history": [
    { "status": "New", "timestamp": "2026-08-10T09:00:00" },
    { "status": "In Progress", "timestamp": "2026-08-11T09:00:00" },
    { "status": "Resolved", "timestamp": "2026-08-13T17:00:00" },
    { "status": "Closed", "timestamp": "2026-08-14T09:00:00" }
  ]
}
```

- `status_history` không cần sắp xếp sẵn — lib tự `Sort-Object` theo `timestamp`.
- `status` là **tên** status (khớp với `StartStatuses`/`EndStatuses` truyền vào), không phải id —
  giống cách `estimate-report` đọc `/issue_statuses.json` thay vì đoán tên (xem
  [estimate-report/references/reference.md](../estimate-report/references/reference.md) nếu cần
  đối chiếu convention).
- `sprint` / `assigned_to` / `tracker` dùng để group — có thể để trống nếu không cần breakdown
  theo chiều đó (ticket sẽ rơi vào group tên rỗng/`$null`, không lỗi).

## Định nghĩa Cycle Time

Từ **lần đầu tiên** ticket vào 1 trong `StartStatuses` (mặc định `In Progress`, `Doing`) đến
**lần đầu tiên sau đó** ticket vào 1 trong `EndStatuses` (mặc định `Closed`, `Resolved`, `Done`).

Chọn "lần đầu tiên" thay vì "lần cuối" có chủ đích: ticket bị `Reopened` rồi làm lại và đóng lần
2 vẫn tính từ mốc bắt đầu thật đầu tiên đến mốc hoàn thành đầu tiên — không bị kéo dài bởi vòng
lặp rework xảy ra sau đó. Muốn đo cả thời gian rework thì cần một metric khác (chưa có trong lib
này), đừng sửa hành vi mặc định.

Ticket bị loại khỏi các chỉ số tổng hợp (nhưng **không lờ đi** — đếm vào `analysis.skipped`):

| `skip_reason` | Ý nghĩa |
| --- | --- |
| `no_start_status` | Chưa từng vào status nào trong `StartStatuses` |
| `not_done_yet` | Đã bắt đầu nhưng chưa từng vào status hoàn thành sau mốc bắt đầu |

## Business days vs Calendar days

- `CalendarDays`: chênh lệch giờ / 24, không loại gì.
- `BusinessDays` (mặc định): cộng dồn số giờ nằm trong ngày Thứ 2–Thứ 6 (loại Thứ 7/CN, và loại
  thêm ngày trong `HolidayDates` nếu truyền vào, format `yyyy-MM-dd`), rồi chia 24. Không giả định
  khung giờ hành chính (9h–18h) vì `status_history` có thể đổi bất kỳ giờ nào — coi cả ngày làm
  việc là 24h khả dụng. Nếu sau này cần giới hạn theo giờ hành chính thật, sửa
  `Get-BusinessHoursBetween` (không sửa các hàm gọi nó).

## Percentile p85

Dùng phương pháp **nearest-rank** (`rank = ceil(P/100 × N)`), không nội suy tuyến tính — đơn
giản, deterministic, và là cách phổ biến nhất cho báo cáo cycle time kiểu Kanban/Jira.

## Các hàm chính trong `lib/cycle-time-calc.ps1`

| Hàm | Việc gì |
| --- | --- |
| `Get-BusinessDaysBetween` / `Get-CalendarDaysBetween` | Khoảng cách 2 mốc thời gian theo 1 trong 2 đơn vị |
| `Get-TicketCycleTime` | Tính cycle time cho 1 ticket từ `status_history` |
| `Get-Median` / `Get-Percentile` / `Get-CycleTimeStats` | Thống kê mô tả (mean/median/p85/min/max) trên 1 mảng số |
| `Group-CycleTimeBy` | Gom nhóm kết quả theo 1 field (`sprint`/`assigned_to`/`tracker`) rồi tính stats từng nhóm |
| `Get-CycleTimeHistogram` | Phân bố cycle time theo bin (mặc định `1,2,3,5,8,13` ngày) |
| `Compare-CycleTimeSprints` | Bảng so sánh sprint theo thứ tự, kèm delta median so với sprint trước |
| `Invoke-CycleTimeAnalysis` | Hàm tổng hợp — gọi 1 lần, trả về object đầy đủ cho layer trình bày |

## Cách chạy thử với fixture

**Lưu ý:** gọi trực tiếp bằng `&` (cùng process) hoặc `.` (dot-source), **không** bọc thêm
`powershell -File ...` lồng bên ngoài — truyền tham số mảng (`-SprintOrder @(...)`) qua ranh giới
process con sẽ bị PowerShell tách thành nhiều argument rời rạc thay vì giữ nguyên mảng.

```powershell
& .\scripts\cycle-time-report.ps1 -TicketsJsonPath .\data\sample\sample-tickets.json `
    -Unit BusinessDays -SprintOrder @('260814','260828')
```

Chạy unit test (không cần fixture, không đụng Redmine):

```powershell
& .\scripts\test-cycle-time-calc.ps1
```

## Status mapping THẬT đã xác nhận (project 37 "ベトナム（VN）", tracker Dev id 12, 2026-08-27)

Tra qua `search_issues -status <id>` rồi đọc `.status.name` trả về:

| status_id | Tên | is_closed |
| --- | --- | --- |
| 1 | New | false |
| 2 | **In Progress** | false |
| 3 | Resolved | false |
| 9 | Verified | false |
| 11 | WFR (Waiting for Release) | false |
| 12 | **Released** | true |

→ Dùng `-StartStatuses @('In Progress') -EndStatuses @('Released')` khi gọi
`Invoke-CycleTimeAnalysis`/`Invoke-CycleTimeGroupAnalysis` cho project này — **không phải**
`Closed`/`Resolved`/`Done` như default cũ của lib (default cũ là placeholder chung chung, dễ gây
lỗi "0 ticket tính được" nếu quên override, đã tự gặp lỗi này khi chạy 260821 lần đầu).

## TODO khi wiring Redmine thật thành script tự động (còn lại)

1. **Tự động hoá query** thay vì gõ tay: viết `Get-CycleTimeTicketsFromRedmine` thật trong
   `scripts/cycle-time-report.ps1` gọi `search_issues` (`fixed_version_id` + `custom_fields:
   {"131":"1", "86":"DEV05：タム"}`) rồi `get_issue -include relations,journals` cho từng ticket,
   convert journal `status_id` (dùng bảng mapping ở trên, gọi 1 lần `search_issues -status <id>`
   nếu project khác để lấy đúng tên) → `status_history` đúng schema.
2. Lọc `related` chỉ giữ `relation_type == 'relates'` (đã chốt với user) trước khi đưa vào
   `Resolve-CycleTimeContentGroup`.
3. Cache pattern: tham khảo `estimate-report/scripts/estimate-by-member-period.ps1` — cache theo
   `{team}_{version}`, cache-first, chỉ refresh khi đổi version hoặc user yêu cầu (query journal
   cho từng ticket khá tốn request, nên cache là bắt buộc cho use-case chạy lại nhiều lần).
4. Sau khi có `Get-CycleTimeTicketsFromRedmine` thật, `cycle-time-report.ps1` nên tự gọi hàm đó
   khi có `-ProjectId`/`-FixedVersionId` thay vì bắt buộc `-TicketsJsonPath` — giữ
   `-TicketsJsonPath` lại cho việc test/debug.
5. Ví dụ tham chiếu đầy đủ (đã chạy thật, đối chiếu tay được): `data/reports/260821-run.ps1` +
   kết quả `data/reports/260821-cycle-time.md`.

## Field mapping Redmine đã xác nhận (tra qua `list_custom_fields`, 2026-08-27)

Dùng đúng các field này khi implement `Get-CycleTimeTicketsFromRedmine` — không đoán tên field
khác:

| Khái niệm | Field Redmine | Cách filter qua `search_issues` |
| --- | --- | --- |
| Target version | field gốc `fixed_version_id` (không phải custom field) | `fixed_version_id: <id lấy từ sprint_versions>` |
| Prod Release = Yes | custom field **id 131** — "Prod Release (本番反映)", kiểu bool | `custom_fields: { "131": "1" }` (`"1"`=Yes, `"0"`=No) |
| Team phụ trách = Dev05 | custom field **id 86** — "担当チーム (Assigned team)" | `custom_fields: { "86": "DEV05：タム" }` (giá trị phải khớp chính xác chuỗi này, có dấu `：` full-width) |

Lưu ý: `search_issues` filter theo `status: "*"` nếu cần lấy cả ticket đã đóng (mặc định chỉ lấy
open).

## Mốc bắt đầu (start date) — đổi từ status sang time log thực tế (2026-08-28)

**Đã đổi theo yêu cầu user:** không còn dùng "lần đầu ticket vào status `In Progress`" — vì
status có thể đổi sớm hơn lúc dev/tester thực sự bắt tay vào làm (đã thấy chênh lệch tới 13 ngày
ở ticket #269360). Định nghĩa mới: **ngày đầu tiên** một ticket con/cháu thuộc **nhánh
"CodingPhase" hoặc "Test"** (loại nhánh "BA・ITCom" — chỉ là liên lạc/estimate, không phải code
hay test thật) được **log time bởi member có tên chứa "Te", "ty", hoặc "ja"** (không phân biệt
hoa/thường).

**Cấu trúc cây thật hỗ trợ định nghĩa này** (quan sát trên toàn bộ 10 root + 7 sub của 260821):
mỗi ticket gốc/tách-tháng có tối đa 3 ticket con trực tiếp, tiêu đề luôn bắt đầu bằng 1 trong 3
tag: `[BA・ITCom]` (hoặc biến thể `[BA・IT Com]`), `[CodingPhase]`, `[Test]`. Toàn bộ ticket
cháu sâu hơn (`[BE]`, `[FE]`, `[Coding]`, `[Study]`, `[Selftest]`, `[TestDev]`, `[TestFruit]`,
`[TestStg]`, `[CreateTcs]`, `[BugFruit]`, `[BugDev]`, `[Fixbug]`, `[ShareViewPoint]`, `[C_PR]`...)
đều nằm dưới 1 trong 2 nhánh `[CodingPhase]`/`[Test]` — **không** nằm dưới `[BA・ITCom]` (nhánh
này luôn là ticket lá, không có con). Vì vậy cách xác định "nhánh CodingPhase/Test" đơn giản nhất:
lấy toàn bộ cây con/cháu của root+sub rồi **loại trừ** riêng ticket `[BA・ITCom]` (và cây con của
nó nếu có).

**Người log "Te/ty/ja" trùng khớp 100% với field 対応者 (Person in-charge, custom field 13)** của
ticket gốc — đã verify: 7 người xuất hiện trong cf13 của toàn bộ 10 ticket gốc 260821 đều có tên
chứa 1 trong 3 chuỗi: `dao.tran Ja`(537), `chi.nguyen Te`(553), `hue.dang Te`(451),
`minh.nguyen Te`(540), `hai.nguyen4 Ja`(567), `vi.do Ty`(524), `huyen.nguyen3 Ja`(682). Có thể
dùng cf13 để lấy nhanh danh sách user_ids cần lọc thay vì đoán theo tên, nếu ticket khác có
thành viên khác.

**Cách lấy dữ liệu thật (đã làm tay, chưa viết script tự động):**

1. Xác định id nhánh CodingPhase/Test: `search_issues -subtree_of <root/sub id> -status "*"
   -fields ["id","subject","parent","spent_hours"]`, loại bỏ ticket có subject bắt đầu
   `[BA・ITCom]`/`[BA・IT Com]` (và con của nó, nếu có).
2. Lấy user_ids liên quan: đọc custom field 13 (対応者) của ticket gốc, hoặc dùng cứng 7 id ở
   trên nếu cùng team/nhóm dev.
3. `list_time_entries -project drjoy_vn -from <ngày sớm hợp lý, vd đầu sprint trước> -to <hôm
   nay> -user_ids [<7 id trên>] -max_results 2000` — **quan trọng**: lọc theo `user_ids` trước
   khi lấy để tránh bị cắt ở mốc 2000 (khác với cách lấy "ngày cuối" ở trên — lọc theo user hẹp
   hơn nhiều so với lọc theo cả project nên **không bị cắt dữ liệu**, đã verify 1129 entry cho cả
   10 group, `returned_count` < 2000 nghĩa là đầy đủ, không truncate).
4. Lọc time entries theo tập id nhánh CodingPhase/Test (bước 1) → `Get-EarliestLogDate` (MIN
   spent_on) = ngày bắt đầu.
5. Không có entry nào khớp → phải báo user, không suy diễn (chưa có hàm sẵn xử lý case này, làm
   tương tự `skip_reason = 'no_time_entries'` của EndMode nếu viết thành script).

**Chưa viết thành hàm/script tái sử dụng được** (khác với `Get-GroupCycleTime -EndMode
LastTimeLog` đã có sẵn) — mới chỉ làm tay qua chat cho version 260821. Muốn tái sử dụng, cần thêm
tham số `-StartMode` tương tự `-EndMode`, nhận `-CodingTestTimeEntries` (đã lọc sẵn theo nhánh +
user) và gọi `Get-EarliestLogDate`.

## Mốc kết thúc (end date) — 2 chế độ, xem `-EndMode` (đổi mặc định thực tế dùng 2026-08-28)

`Get-GroupCycleTime`/`Invoke-CycleTimeGroupAnalysis` có tham số `-EndMode`:

- `'Status'` (giá trị mặc định của tham số, giữ để tương thích ngược) — mốc kết thúc = lúc
  **ticket gốc** chuyển sang 1 trong `EndStatuses` (vd `Released`). Đây là cách tính **ban đầu**
  của skill (2026-08-27).
- `'LastTimeLog'` — mốc kết thúc = ngày **log time cuối cùng** (`spent_on` lớn nhất) trong toàn bộ
  **cây con/cháu thật của Redmine** (`parent_id`/`child_id`, KHÁC với "ticket con" tách tháng qua
  `relates`) của **cả ticket gốc lẫn ticket tách tháng** (nếu group bị split). **Đây là cách tính
  user đã chốt dùng thật (2026-08-28)** — lý do: ngày Released chỉ phản ánh lúc Redmine đổi status,
  có thể trễ vài ngày so với lúc công việc thực sự xong (chờ lịch release), trong khi ngày log
  time phản ánh đúng lúc còn người thực sự làm việc trên ticket.

Khi dùng `EndMode='LastTimeLog'`, phải tự fetch `-TimeEntries` (mảng object có `.spent_on`) rồi
truyền vào — hàm KHÔNG tự gọi Redmine. Với `Invoke-CycleTimeGroupAnalysis`, truyền
`-TimeEntriesByRootId` (hashtable `"<root_id>" -> time entries array`, mỗi entry đã gom đủ toàn bộ
cây con/cháu của root + sub).

**Cách lấy time entries thật (đã làm tay 260821, chưa viết thành script tự động):**

1. Lấy cây con/cháu: `search_issues -subtree_of <ticket_id> -status "*" -fields ["id","spent_hours"]`
   cho CẢ root lẫn sub tách tháng. Chỉ giữ id có `spent_hours > 0` (loại bớt hầu hết — phần lớn
   ticket con/cháu không có giờ log trực tiếp, giờ dồn lên `total_spent_hours` của tổ tiên).
2. `list_time_entries` của MCP **chỉ nhận 1 `issue_id`/lần gọi** (không nhận mảng) — với hàng
   trăm ticket con/cháu, tra từng cái sẽ quá tốn request. Giải pháp thay thế đã dùng: gọi
   `list_time_entries -project drjoy_vn -from <ngày bắt đầu sprint trước> -to <hôm nay>` (không
   filter issue_id) lấy tối đa `max_results` (2000, kết quả có thể **bị cắt** vì cả team log
   nhiều hơn 2000 dòng trong khoảng đó), rồi lọc client-side theo tập id đã có ở bước 1.
   - Kết quả trả về có vẻ sắp **mới nhất trước** (entry đầu tiên khi query `max_results=1` không
     filter gì luôn là ngày hôm nay) — vì mục đích chỉ cần MAX(spent_on), bị cắt bớt entry CŨ
     không ảnh hưởng kết quả, chỉ cần tin sort order là mới→cũ.
   - **Giới hạn phải nói rõ với user**: cách này KHÔNG lấy được full lịch sử time log (không dùng
     để cộng tổng giờ), chỉ đủ tin cậy để tìm NGÀY CUỐI CÙNG. Muốn chính xác tuyệt đối phải gọi
     `list_time_entries -issue_id <id>` cho từng ticket một (tốn request hơn nhiều).
3. Ticket/group không có bất kỳ id nào trong cây có `spent_hours > 0`, hoặc không tìm thấy entry
   nào khớp → `skip_reason = 'no_time_entries'`, không suy diễn ngày.

## Logic "content group" — ticket gốc bị tách thành nhiều ticket con (2026-08-27)

Nghiệp vụ thật: 1 ticket gốc (Prod Release = Yes) có thể được PM tách trước thành nhiều ticket
con để dev làm sớm — tiêu đề ticket gốc/con chứa cụm kiểu "triển khai một phần vào tháng 7" /
"phát triển một phần vào tháng 6". Cycle time đúng của nội dung đó phải tính **từ ngày bắt đầu
ticket con đầu tiên đến ngày ticket gốc hoàn thành** — không chỉ tính riêng ticket gốc, vì sẽ bỏ
sót thời gian đã làm trước đó ở ticket con.

Logic này nằm ở **file riêng** [scripts/lib/cycle-time-groups.ps1](../scripts/lib/cycle-time-groups.ps1)
(dot-source SAU `cycle-time-calc.ps1`), tách khỏi lib tính-1-ticket để không phá vỡ use-case đơn
giản (tính cycle time thường, không quan tâm tách ticket) — 2 file độc lập, dùng chung được.

| Hàm | Việc gì |
| --- | --- |
| `Test-PartialReleaseTitle` | Regex nhận diện tiêu đề "... một phần vào tháng X" (cấu hình được qua `-TriggerPatterns`, không hard-code 1 câu) |
| `Resolve-CycleTimeContentGroup` | Từ 1 ticket gốc (đã có sẵn `.related`), lọc ra các ticket con có tiêu đề khớp mẫu |
| `Get-GroupCycleTime` | start = sớm nhất trong group (gốc + con), end = lúc ticket **gốc** đóng |
| `Invoke-CycleTimeGroupAnalysis` | Bản tổng hợp tương đương `Invoke-CycleTimeAnalysis` nhưng đơn vị là 1 group, không phải 1 ticket |

**Đã chốt với user (2026-08-27):**

- Ticket con lấy từ trường `related` của ticket gốc (Redmine `get_issue -include relations`) —
  **chỉ tính loại quan hệ `relates` ("relates to")**, bỏ qua `precedes`/`blocks`/`copied_to`...
  Khi implement, lọc `relation.relation_type == 'relates'` trước khi đưa vào
  `Resolve-CycleTimeContentGroup` (hàm này không tự lọc loại quan hệ, chỉ lọc theo tiêu đề — lọc
  loại quan hệ phải làm ở bước chuẩn bị `.related` trước khi gọi).
- Target version: **user sẽ gửi tên/ID cụ thể ở tin nhắn sau** — chưa có version nào được xác
  nhận, không tự đoán/lấy version hiện tại thay thế.

**Vẫn cần lưu ý khi implement:**

- Ticket con dùng để tính cycle time **cũng phải** có Team phụ trách = Dev05 (custom field 86 =
  `"DEV05：タム"`) — lọc field này trên cả ticket con, không chỉ ticket gốc, đúng yêu cầu gốc của
  user ("Tất cả các ticket được mang ra tính toán đều phải có team phụ trách là Dev05").
- 2 mẫu regex mặc định phân biệt "triển khai" (ticket gốc) vs "phát triển" (ticket con) theo đúng
  ví dụ user đưa — nếu thực tế xuất hiện biến thể khác (ví dụ chỉ có "... một phần vào tháng X"
  không kèm động từ, hoặc động từ khác), phải bổ sung `-TriggerPatterns`, không tự đoán thêm regex
  mới vào code.
