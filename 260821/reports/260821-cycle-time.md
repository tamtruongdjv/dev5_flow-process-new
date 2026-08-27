# Cycle Time — Target version 260821 (Dev05, Prod Release = Yes)

Nguồn: Redmine, `fixed_version_id=271` (260821) + custom field 131 "Prod Release"=Yes + custom
field 86 "Team phụ trách"=`DEV05：タム`. Ticket bị tách theo tháng (`【N月一部実装】` ở ticket gốc,
`【N月事前開発】` ở ticket con — quan hệ `relates`, cùng Team Dev05) được gộp thành 1 group.

**Cách tính cycle time (bản cuối, 2026-08-28):**
- **Bắt đầu** = ngày đầu tiên 1 ticket con/cháu thuộc nhánh **"CodingPhase" hoặc "Test"** (loại
  nhánh "BA・ITCom" — chỉ liên lạc/estimate) được **log time bởi member Dev/Test** (tên chứa
  "Te"/"ty"/"ja" — trùng khớp field 対応者 của ticket) — **không còn dùng lúc ticket chuyển status
  "In Progress"** nữa, vì status có thể đổi sớm hơn nhiều so với lúc thực sự bắt tay vào code/test.
- **Kết thúc** = ngày log time cuối cùng trong toàn bộ cây con/cháu (không giới hạn nhánh) của
  root và ticket tách tháng — **không tính đến ngày Released**.

> *Nhận xét (tham khảo):* So với 2 lần đổi trước (start=In Progress/end=Released →
> start=In Progress/end=log cuối → **start=log CodingPhase/Test đầu/end=log cuối**), mean cycle
> time giảm dần: 32.96 → 28.84 → **27.4 ngày làm việc**. Một số ticket có chênh lệch lớn giữa
> "In Progress" và log thực tế đầu tiên — #269360 lùi 13 ngày (status đổi 07-08 nhưng log
> Coding/Test đầu tiên là 07-21), #272264 lùi 5 ngày — cho thấy status ticket không phải lúc nào
> cũng phản ánh đúng thời điểm bắt đầu code/test thật.

## Tổng quan (10 ticket/group)

| Đơn vị | count | mean | median | p85 | min | max |
| --- | --- | --- | --- | --- | --- | --- |
| Ngày làm việc | 10 | 27.4 | 28 | 35 | 14 | 40 |
| Ngày lịch | 10 | 38.4 | 39 | 49 | 20 | 56 |

## Chi tiết từng ticket/group

| Ticket gốc | Bị tách? | Bắt đầu (log Coding/Test đầu) | Log time cuối | Cycle time (ngày làm việc) | Cycle time (ngày lịch) |
| --- | --- | --- | --- | --- | --- |
| [#267155](https://redmine.famishare.jp/issues/267155) JP_at0023 Osaka OT comment | Có | 2026-06-25 | 2026-08-20 | **40** | 56 |
| [#267149](https://redmine.famishare.jp/issues/267149) JP_AT0029 CSV Excel | Có | 2026-06-30 | 2026-08-18 | **35** | 49 |
| [#265139](https://redmine.famishare.jp/issues/265139) JP_AT0060 Nagasaki payroll | Có | 2026-07-01 | 2026-08-18 | **34** | 48 |
| [#259352](https://redmine.famishare.jp/issues/259352) JP_AT0060 Kinki CSV cải sửa | Có | 2026-07-08 | 2026-08-19 | **30** | 42 |
| [#259354](https://redmine.famishare.jp/issues/259354) JP_AT0060 Kinki template tháng | Có | 2026-07-10 | 2026-08-20 | **29** | 41 |
| [#259356](https://redmine.famishare.jp/issues/259356) JP_AT0029 Kinki leave request | Có | 2026-07-14 | 2026-08-20 | **27** | 37 |
| [#259353](https://redmine.famishare.jp/issues/259353) JP_AT0060 Kinki template ngày | Có | 2026-07-14 | 2026-08-19 | **26** | 36 |
| [#269360](https://redmine.famishare.jp/issues/269360) JP_AT0001 mở rộng tính 有給 | Không | 2026-07-21 | 2026-08-19 | **21** | 29 |
| [#272262](https://redmine.famishare.jp/issues/272262) JP_AT0060 Kasai payroll fix | Không | 2026-07-24 | 2026-08-19 | **18** | 26 |
| [#272264](https://redmine.famishare.jp/issues/272264) JP_AT0060 Yakumo payroll fix | Không | 2026-07-29 | 2026-08-18 | **14** | 20 |

## Theo loại ticket (Ticket Type, ngày làm việc)

| Loại | count | mean | median |
| --- | --- | --- | --- |
| Feature | 7 | 30.29 | 29 |
| Improvement | 3 | 20.67 | 18 |

## Tách vs không tách (ngày làm việc)

| | count | mean | median |
| --- | --- | --- | --- |
| Bị tách theo tháng | 7 | 31.57 | 30 |
| Không tách | 3 | 17.67 | 18 |

## Cách xác định "log Coding/Test đầu tiên"

Mỗi ticket gốc/tách-tháng có tối đa 3 ticket con trực tiếp, tiêu đề luôn bắt đầu bằng 1 trong 3
tag: `[BA・ITCom]` (liên lạc/estimate — **loại**), `[CodingPhase]` (dẫn tới `[BE]`/`[FE]`/
`[Coding]`/`[Study]`...), `[Test]` (dẫn tới `[TestDev]`/`[TestFruit]`/`[CreateTcs]`/`[BugFruit]`...).
Lấy toàn bộ cây con/cháu, loại nhánh `[BA・ITCom]`, rồi tìm `spent_on` **nhỏ nhất** trong các
time entry do 1 trong 7 member sau log (trùng khớp field 対応者 của toàn bộ 10 ticket gốc):
`dao.tran Ja`, `chi.nguyen Te`, `hue.dang Te`, `minh.nguyen Te`, `hai.nguyen4 Ja`, `vi.do Ty`,
`huyen.nguyen3 Ja`.

> *Nhận xét (tham khảo):* Lọc `list_time_entries` theo `user_ids` (7 người) thay vì theo cả
> project giúp tránh bị cắt dữ liệu ở mốc 2000 dòng (đã verify: 1129 entry cho toàn bộ 10 group,
> không bị truncate) — khác với cách lấy "ngày cuối" ở bản trước (lọc theo cả project, có nguy cơ
> thiếu entry cũ). Cách này chính xác hơn cho việc tìm MIN(spent_on).

## Ghi chú giới hạn

- Ticket con (tách tháng) chỉ tính quan hệ `relates` (đã chốt với user).
- Danh sách 7 member "Te/ty/ja" lấy từ field 対応者 của 10 ticket gốc trong đợt này — nếu áp dụng
  cho version khác có member khác, cần lấy lại danh sách 対応者 tương ứng, không dùng cứng 7 id này.
- Cycle time "ngày làm việc" tính bằng cách loại Thứ 7/CN, chưa loại ngày lễ VN/JP.
- Logic này (start = CodingPhase/Test + role filter) mới làm tay, **chưa viết thành script tự
  động** — xem TODO trong `references/reference.md`.

## Lịch sử thay đổi

- **2026-08-27**: bản đầu tiên — start = lần đầu status "In Progress", end = ngày Released.
- **2026-08-28** (lần 1): đổi end = ngày log time cuối cùng trong cây con/cháu, không tính ngày
  Released (mean 32.96 → 28.84 ngày làm việc).
- **2026-08-28** (lần 2, bản hiện tại): đổi thêm start = ngày log time đầu tiên trên nhánh
  CodingPhase/Test bởi member Dev/Test (Te/ty/ja), không dùng status "In Progress" nữa (mean
  28.84 → 27.4 ngày làm việc).
