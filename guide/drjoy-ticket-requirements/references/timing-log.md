# Timing log — Mode A/B thực tế（touch / wall-clock agent）

> Mục đích: cập nhật bảng **Ước lượng thời gian** trong `SKILL.md` theo số đo thật.  
> **Không** tính thời gian BA yêu cầu sửa sau draft（fix layout, thuật ngữ, skill doc…）.

Cách đo: timestamp lệnh BA `Phân tích ticket #…` → timestamp báo xong Mode A（REQ + Q&A + sync Sheet）trong transcript.

---

## Mẫu đã đo

| Ngày | Ticket | Mode | Profile / flow | Output | Agent（wall-clock） | Ghi chú |
| ---- | ------ | ---- | -------------- | ------ | ------------------ | ------- |
| 2026-08-03 | [#272614](https://redmine.famishare.jp/issues/272614) | **A** | **M** / EXPORT-FILTER（AT0073 Dayoff Report） | 3 REQ + 4 Q&A; sync `1.REQ` + `2.Q&A` | **~7 phút**（16:04→16:11 JST） | File `requirements.md` tạo 16:08. **Không** tính sửa lệch cột（từ 16:11） |
| 2026-08-21 | [#272614](https://redmine.famishare.jp/issues/272614) | **B** | **M** / EXPORT-FILTER — áp Q1/Q3/Q4/Q5 Done; **không** áp Q2 (New) | Sửa REQ#1 Description; sync `1.REQ`; **không** tạo cột Update（REQ chưa từng Approved） | **~3 phút**（11:09:18→11:11:48 JST） | Đo bằng `Get-Date` trong phiên. `check_md_sheet_sync` PASS 11:12:00. Chi tiết: `evidence-log.md` Log #3 |
| 2026-08-21 | [#276987](https://redmine.famishare.jp/issues/276987) | **A** | **L** / PAYROLL-NEW（Hướng A — 和歌山県立医科大学 給与連携開発） | 3 REQ overview (#265139 style) + 2 Q&A; sync `1.REQ` + `2.Q&A` | **~4–5 phút**（gen thực tế; ~4–5 phút chờ mạng không tính） | Wall-clock phiên 12:16→12:25 gồm downtime mạng. Chi tiết: `evidence-log.md` Log #4 |
| 2026-08-21 | [#276997](https://redmine.famishare.jp/issues/276997) | **A** | **M** / DISPLAY-LOGIC-UNIFY（AT0001/AT0000/AP9014） | 2 REQ + 4 Q&A; sync `1.REQ` + `2.Q&A` | **~7 phút**（13:18:08→13:25:02 JST） | Điều tra sạch (không copy ticket khác). Preview Gate: preview ~3′17″ → BA OK → ghi/sync ~3′. Chi tiết: `evidence-log.md` Log #5 |
| 2026-07-31 | [#273987](https://redmine.famishare.jp/issues/273987) | **A** | **S** / Bug — AT0049 import CSV | `1.VN_Report` 1.1+1.2+2; backup `bug-report.md` | **~9 phút** draft（17:56→18:05 JST） | Clone [#258633](https://redmine.famishare.jp/issues/258633). **~21 phút** wall-clock gồm 3 vòng BA sửa format. Chi tiết: `evidence-log.md` Log #6 |
| 2026-08-20 | [#250743](https://redmine.famishare.jp/issues/250743) | **A** | **S** / Bug — AT0049+AT0026+AT0051 | `1.VN_Report` 1.1+1.2+**1.3** | **~10 phút** gen + review (tổng) | Ticket production. BA xác nhận ngày test 2026-08-20; **không** có transcript timestamp. Chi tiết: `evidence-log.md` Log #7 |

### Chi tiết #272614 — Mode A（2026-08-03）

| Mốc | Thời điểm（JST） |
| --- | ---------------- |
| BA: Phân tích ticket | 16:04 |
| Tạo `requirements.md` + `qa-proposed.md` | 16:08 |
| Agent báo xong Mode A（cổng chất lượng） | ~16:10–16:11 |
| BA báo lệch cột（**bắt đầu sửa — không tính**) | 16:11 |

### Chi tiết #272614 — Mode B（2026-08-21）

| Mốc | Thời điểm（JST） |
| --- | ---------------- |
| BA: Mode B + đo evidence | 11:09:18 |
| Đọc Sheet `2.Q&A` + lọc Done | ~11:10 |
| Sửa `requirements.md` + validate PASS | 11:10:58 |
| Sync `1.REQ` + đọc lại khớp | 11:11:48 |
| `check_md_sheet_sync.py` PASS | 11:12:00 |

### Chi tiết #276997 — Mode A（2026-08-21, điều tra sạch + Preview Gate）

| Mốc | Thời điểm（JST） |
| --- | ---------------- |
| Start（fresh analysis, không tham chiếu ticket khác） | 13:18:08 |
| Preview sẵn（agent → chat, chưa ghi file） | 13:21:25 |
| BA OK | ~13:22 |
| Ghi file + validate + sync xong | 13:25:02 |
| **Agent đến preview** | **~3 phút 17 giây** |
| **Wall-clock Mode A hoàn chỉnh**（Start → sync xong sau OK） | **~7 phút** |

### Chi tiết #273987 — Mode A Bug（2026-07-31）

| Mốc | Thời điểm（JST） |
| --- | ---------------- |
| BA: Phân tích ticket | 17:56 |
| Draft đầu + ghi Sheet 1.1/1.2/2 | ~18:05 |
| BA feedback vòng 1 | 18:05 |
| BA feedback vòng 2 | 18:09 |
| BA feedback vòng 3 (layout + user) | 18:13 |
| BA xác nhận OK | ~18:17 |
| **Agent draft đầu** | **~9 phút** |
| **Wall-clock hoàn chỉnh**（gồm 3 vòng BA sửa Sheet） | **~21 phút** |

**Kết luận dùng cho skill:** Mode A Profile **M** ≈ **5–10 phút**（mẫu **7′** #272614, **~7′** #276997 có Preview Gate）. Profile **S** Bug ≈ **3–9 phút** draft（mẫu **~9′** #273987）. Payroll Hướng A overview ≈ **4–5 phút**（#276987）. Mode B ≈ **2–5 phút**（mẫu **~3′**）.

---

## BA touch time（quan sát BA — chưa đo stopwatch từng ticket）

| Pha | BA quan sát（2026-08-03） |
| --- | ------------------------ |
| Mode A — review sau draft | ~5–10 phút / ticket（skill ổn định） |
| Mode B — apply Q&A | vài phút / lượt |
| Mode B — review sau apply | **~5 phút** / lượt（#272614 BA tự báo 2026-08-21） |

→ Bảng `SKILL.md` dùng **touch time**, không dùng calendar chờ khách trả lời Q&A.
