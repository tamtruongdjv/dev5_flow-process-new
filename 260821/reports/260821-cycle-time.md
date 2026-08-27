# Cycle Time — Target version 260821 (Dev05, Prod Release = Yes)

Nguồn: Redmine, `fixed_version_id=271` (260821) + custom field 131 "Prod Release"=Yes + custom
field 86 "Team phụ trách"=`DEV05：タム`. Ticket bị tách theo tháng (`【N月一部実装】` ở ticket gốc,
`【N月事前開発】` ở ticket con — quan hệ `relates`, cùng Team Dev05) được gộp cycle time từ ngày bắt
đầu ticket con sớm nhất đến **ngày log time cuối cùng** trong toàn bộ cây con/cháu (parent→child
thật của Redmine) của cả ticket gốc lẫn ticket tách tháng — **không tính đến ngày Released**
(đã đổi theo yêu cầu 2026-08-28; bản trước dùng ngày Released, xem lịch sử ở cuối file).

> *Nhận xét (tham khảo):* Sau khi đổi mốc kết thúc sang "ngày log time cuối" thay vì "ngày
> Released", cycle time toàn bộ 10 ticket/group **giảm** so với bản trước (mean 32.96 → 28.84
> ngày làm việc) — chênh lệch này chính là khoảng "chờ release" (từ lúc hết việc thực tế đến lúc
> Redmine chuyển status Released), dao động khoảng 3–6 ngày làm việc mỗi ticket. 7/10 ticket vẫn
> bị tách làm trước 1 tháng và vẫn có cycle time dài hơn nhóm không tách (mean 31.85 vs 21.83
> ngày làm việc).

## Tổng quan (10 ticket/group)

| Đơn vị | count | mean | median | p85 | min | max |
| --- | --- | --- | --- | --- | --- | --- |
| Ngày làm việc | 10 | 28.84 | 29.33 | 34.93 | 16.83 | 39.74 |
| Ngày lịch | 10 | 40.64 | 41.33 | 48.93 | 24.83 | 55.74 |

## Chi tiết từng ticket/group

| Ticket gốc | Bị tách? | Ticket con | Bắt đầu (sớm nhất) | Log time cuối | Cycle time (ngày làm việc) | Cycle time (ngày lịch) |
| --- | --- | --- | --- | --- | --- | --- |
| [#267155](https://redmine.famishare.jp/issues/267155) JP_at0023 Osaka OT comment | Có | [#267159](https://redmine.famishare.jp/issues/267159) | 2026-06-25 | 2026-08-20 | **39.74** | 55.74 |
| [#267149](https://redmine.famishare.jp/issues/267149) JP_AT0029 CSV Excel | Có | [#267754](https://redmine.famishare.jp/issues/267754) | 2026-06-30 | 2026-08-18 | **34.93** | 48.93 |
| [#265139](https://redmine.famishare.jp/issues/265139) JP_AT0060 Nagasaki payroll | Có | [#268090](https://redmine.famishare.jp/issues/268090) | 2026-06-30 | 2026-08-18 | **34.83** | 48.83 |
| [#269360](https://redmine.famishare.jp/issues/269360) JP_AT0001 mở rộng tính 有給 | Không | — | 2026-07-08 | 2026-08-19 | **29.83** | 41.83 |
| [#259356](https://redmine.famishare.jp/issues/259356) JP_AT0029 Kinki leave request | Có | [#269582](https://redmine.famishare.jp/issues/269582) | 2026-07-09 | 2026-08-20 | **29.83** | 41.83 |
| [#259354](https://redmine.famishare.jp/issues/259354) JP_AT0060 Kinki template tháng | Có | [#269877](https://redmine.famishare.jp/issues/269877) | 2026-07-10 | 2026-08-20 | **28.83** | 40.83 |
| [#259352](https://redmine.famishare.jp/issues/259352) JP_AT0060 Kinki CSV cải sửa | Có | [#269880](https://redmine.famishare.jp/issues/269880) | 2026-07-09 | 2026-08-19 | **28.83** | 40.83 |
| [#259353](https://redmine.famishare.jp/issues/259353) JP_AT0060 Kinki template ngày | Có | [#269878](https://redmine.famishare.jp/issues/269878) | 2026-07-14 | 2026-08-19 | **25.95** | 35.95 |
| [#272262](https://redmine.famishare.jp/issues/272262) JP_AT0060 Kasai payroll fix | Không | — | 2026-07-23 | 2026-08-19 | **18.83** | 26.83 |
| [#272264](https://redmine.famishare.jp/issues/272264) JP_AT0060 Yakumo payroll fix | Không | — | 2026-07-24 | 2026-08-18 | **16.83** | 24.83 |

## Theo loại ticket (Ticket Type, ngày làm việc)

| Loại | count | mean | median |
| --- | --- | --- | --- |
| Feature | 7 | 31.99 | 29.83 |
| Improvement | 3 | 21.50 | 18.83 |

## Tách vs không tách (ngày làm việc)

| | count | mean | median |
| --- | --- | --- | --- |
| Bị tách theo tháng | 7 | 31.85 | 29.83 |
| Không tách | 3 | 21.83 | 18.83 |

## Cách tính "ngày log time cuối cùng"

Với mỗi ticket gốc (và ticket tách tháng nếu có), lấy toàn bộ **cây con/cháu thật trong Redmine**
(quan hệ parent→child, khác với "ticket con" tách tháng qua `relates`) — ví dụ #267155 có 10 ticket
con/cháu, #267159 (sub) có thêm 17 ticket con/cháu nữa, tổng 29 ticket cho group này. Trong toàn bộ
tập đó, ticket nào có `spent_hours > 0` mới được tra time entry (Redmine time log) để tìm
`spent_on` mới nhất. Ngày lớn nhất tìm được trong cả group = mốc kết thúc.

> *Nhận xét (tham khảo):* `list_time_entries` của MCP chỉ lọc được 1 `issue_id` mỗi lần gọi
> (không nhận mảng) — với ~320 ticket con/cháu tổng cộng, tra từng ticket một sẽ quá tốn request.
> Đã dùng cách thay thế: lấy 2000 time entry gần nhất của toàn project (`drjoy_vn`), lọc theo tập
> id liên quan mỗi group. Vì API trả entry mới nhất trước, và ta chỉ cần MAX(spent_on), cách này
> đủ tin cậy cho mục đích tìm ngày cuối — nhưng **không phải** full lịch sử log time (không dùng
> được cho việc đếm tổng giờ chính xác 100%, chỉ dùng được để tìm ngày cuối). Nếu cần chính xác
> tuyệt đối, phải tra `list_time_entries -issue_id` cho từng ticket một.

## Ghi chú giới hạn

- Ticket con (tách tháng) chỉ tính quan hệ `relates` (đã chốt với user) — loại quan hệ khác
  (`precedes`, `blocks`...) không được gộp vào group.
- Assignee toàn bộ 10 ticket đều là 1 người (タム tam.truong) nên không có breakdown theo member.
- Cycle time "ngày làm việc" tính bằng cách loại Thứ 7/CN, chưa loại ngày lễ VN/JP.

## Lịch sử thay đổi

- **2026-08-27**: bản đầu tiên, end = ngày ticket gốc chuyển status Released.
- **2026-08-28**: đổi end = ngày log time cuối cùng trong cây con/cháu (root + ticket tách tháng),
  theo yêu cầu — không tính đến ngày release nữa (mean giảm từ 32.96 → 28.84 ngày làm việc).
