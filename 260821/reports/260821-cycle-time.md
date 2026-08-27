# Cycle Time — Target version 260821 (Dev05, Prod Release = Yes)

Nguồn: Redmine, `fixed_version_id=271` (260821) + custom field 131 "Prod Release"=Yes + custom
field 86 "Team phụ trách"=`DEV05：タム`. Ticket bị tách theo tháng (`【N月一部実装】` ở ticket gốc,
`【N月事前開発】` ở ticket con — quan hệ `relates`, cùng Team Dev05) được gộp cycle time từ ngày bắt
đầu ticket con sớm nhất đến ngày ticket gốc Released.

> *Nhận xét (tham khảo):* 7/10 ticket đã từng bị tách làm trước 1 tháng (tháng 6–7) rồi mới release
> chính thức trong đợt 260821 — cycle time thực tế của các ticket này dài hơn đáng kể so với 3
> ticket không tách (32–43 ngày làm việc vs 22–34 ngày làm việc), phần lớn do khoảng chờ giữa lúc
> ticket con xong và lúc release chính thức, không phải do thời gian code kéo dài liên tục.

## Tổng quan (10 ticket/group)

| Đơn vị | count | mean | median | p85 | min | max |
| --- | --- | --- | --- | --- | --- | --- |
| Ngày làm việc | 10 | 32.96 | 32.95 | 40.04 | 21.95 | 42.86 |
| Ngày lịch | 10 | 46.76 | 46.95 | 56.04 | 31.95 | 60.86 |

## Chi tiết từng ticket/group

| Ticket gốc | Bị tách? | Ticket con | Bắt đầu (sớm nhất) | Released | Cycle time (ngày làm việc) | Cycle time (ngày lịch) |
| --- | --- | --- | --- | --- | --- | --- |
| [#267155](https://redmine.famishare.jp/issues/267155) JP_at0023 Osaka OT comment | Có | [#267159](https://redmine.famishare.jp/issues/267159) | 2026-06-25 | 2026-08-25 | **42.86** | 60.86 |
| [#267149](https://redmine.famishare.jp/issues/267149) JP_AT0029 CSV Excel | Có | [#267754](https://redmine.famishare.jp/issues/267754) | 2026-06-30 | 2026-08-25 | **40.04** | 56.04 |
| [#265139](https://redmine.famishare.jp/issues/265139) JP_AT0060 Nagasaki payroll | Có | [#268090](https://redmine.famishare.jp/issues/268090) | 2026-06-30 | 2026-08-25 | **39.95** | 55.95 |
| [#259352](https://redmine.famishare.jp/issues/259352) JP_AT0060 Kinki CSV cải sửa | Có | [#269880](https://redmine.famishare.jp/issues/269880) | 2026-07-09 | 2026-08-25 | **32.95** | 46.95 |
| [#259356](https://redmine.famishare.jp/issues/259356) JP_AT0029 Kinki leave request | Có | [#269582](https://redmine.famishare.jp/issues/269582) | 2026-07-09 | 2026-08-25 | **32.95** | 46.95 |
| [#269360](https://redmine.famishare.jp/issues/269360) JP_AT0001 mở rộng tính 有給 | Không | — | 2026-07-08 | 2026-08-25 | **33.95** | 47.95 |
| [#259354](https://redmine.famishare.jp/issues/259354) JP_AT0060 Kinki template tháng | Có | [#269877](https://redmine.famishare.jp/issues/269877) | 2026-07-10 | 2026-08-25 | **31.95** | 45.95 |
| [#259353](https://redmine.famishare.jp/issues/259353) JP_AT0060 Kinki template ngày | Có | [#269878](https://redmine.famishare.jp/issues/269878) | 2026-07-14 | 2026-08-25 | **30.06** | 42.06 |
| [#272262](https://redmine.famishare.jp/issues/272262) JP_AT0060 Kasai payroll fix | Không | — | 2026-07-23 | 2026-08-25 | **22.95** | 32.95 |
| [#272264](https://redmine.famishare.jp/issues/272264) JP_AT0060 Yakumo payroll fix | Không | — | 2026-07-24 | 2026-08-25 | **21.95** | 31.95 |

## Theo loại ticket (Ticket Type, ngày làm việc)

| Loại | count | mean | median | p85 |
| --- | --- | --- | --- | --- |
| Feature | 7 | 35.97 | 33.95 | 40.04 |
| Improvement | 3 | 25.95 | 22.95 | 32.95 |

## Phân bố (ngày làm việc)

Toàn bộ 10 ticket/group đều rơi vào khoảng **≥13 ngày làm việc** — không có ticket nào cycle time
ngắn trong đợt release này (bin 1–2/2–3/3–5/5–8/8–13 đều 0).

## Ghi chú giới hạn

- Ticket con chỉ tính quan hệ `relates` (đã chốt với user) — nếu có ticket con dùng loại quan hệ
  khác (`precedes`, `blocks`...) sẽ không được gộp vào group.
- Assignee toàn bộ 10 ticket đều là 1 người (タム tam.truong) nên không có breakdown theo member.
- Cycle time "ngày làm việc" tính bằng cách loại Thứ 7/CN, chưa loại ngày lễ VN/JP (chưa có danh
  sách holiday truyền vào).
