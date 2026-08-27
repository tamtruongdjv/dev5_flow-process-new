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
| 2026-08-21 | [#276987](https://redmine.famishare.jp/issues/276987) | **A** | **L** / PAYROLL-NEW（Hướng A — 和歌山県立医科大学 給与連携開発） | 3 REQ overview (#265139 style) + 2 Q&A; sync `1.REQ` + `2.Q&A` | **~4–5 phút**（gen thực tế; ~4–5 phút chờ mạng không tính） | Ticket **AI Skill Test** (không phải ticket thật) — wall-clock phiên 12:16→12:25 gồm downtime mạng, **không dùng làm mẫu skill**. Lần 1 viết sai khung Hiện tại/Update, BA sửa lại — xem `fail-cases.md` FC-09. Đã bị `#276888` (ticket thật, Log #11) thay thế cho mục đích lấy mẫu Payroll Hướng A |
| 2026-08-21 | [#276997](https://redmine.famishare.jp/issues/276997) | **A** | **M** / DISPLAY-LOGIC-UNIFY（AT0001/AT0000/AP9014） | 2 REQ + 4 Q&A; sync `1.REQ` + `2.Q&A` | **~7 phút**（13:18:08→13:25:02 JST） | Điều tra sạch (không copy ticket khác). Preview Gate: preview ~3′17″ → BA OK → ghi/sync ~3′. Chi tiết: `evidence-log.md` Log #5 |
| 2026-07-31 | [#273987](https://redmine.famishare.jp/issues/273987) | **A** | **S** / Bug — AT0049 import CSV | `1.VN_Report` 1.1+1.2+2; backup `bug-report.md` | **~9 phút** draft（17:56→18:05 JST） | Clone [#258633](https://redmine.famishare.jp/issues/258633). **~21 phút** wall-clock gồm 3 vòng BA sửa format. Chi tiết: `evidence-log.md` Log #6 |
| 2026-08-20 | [#250743](https://redmine.famishare.jp/issues/250743) | **A** | **S** / Bug — AT0049+AT0026+AT0051 | `1.VN_Report` 1.1+1.2+**1.3** | **~10 phút** gen + review (tổng) | Ticket production. BA xác nhận ngày test 2026-08-20; **không** có transcript timestamp. Chi tiết: `evidence-log.md` Log #7 |
| 2026-08-27 | [#276888](https://redmine.famishare.jp/issues/276888) | **A** | **L** / PAYROLL-NEW (Hướng A, **ticket production thật**, không Q&A theo lệnh BA) | 3 REQ overview + 1 Reference; sync `1.REQ`; **không** ghi `2.Q&A` | **~7 phút 51 giây** (15:01:42→15:09:33 JST) | Bao gồm bước đọc ticket #276987 (AI Skill Test cùng bệnh viện) làm tham chiếu + verify chéo file spec đúng ticket. Chi tiết: `evidence-log.md` Log #11 |
| 2026-08-24 | [#277857](https://redmine.famishare.jp/issues/277857) | **A** | **L** / AT0073 年間出勤簿 8 điểm | 8 REQ + 10 Q&A; draft + Preview Gate BA OK | **~9 phút 05 giây**（17:48:49→17:57:54 JST） | Nhánh B (`1.REQ` trống). BA review sau: chưa đo riêng. Chi tiết: `meta.md` ticket + `evidence-log.md` Log #8 |
| 2026-08-25 | [#277857](https://redmine.famishare.jp/issues/277857) | **A** (bước còn lại) | **L** — hoàn tất sync `2.Q&A` gộp sau Preview Gate hôm trước | Ghi 10 câu `質問_JP` + tô đỏ High trên tab `2.Q&A` | **~2 phút 40 giây**（12:39:33→12:42:13 JST） | **Không** cộng gộp với dòng 2026-08-24 (2 lượt tách rời, có khoảng nghỉ). Chi tiết: `evidence-log.md` Log #8 |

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

**Kết luận dùng cho skill (cập nhật 2026-08-27 — xem Log #8–#11):** Mode A Profile **M** ≈ **5–10 phút**（mẫu **7′** #272614, **~7′** #276997 có Preview Gate）. Profile **S** Bug ≈ **3–9 phút** draft（mẫu **~9′** #273987）. Profile **L** payroll Hướng A: **~4–5′** khi **có kèm Q&A**（#276987）vs **~7′51″** khi **BA yêu cầu bỏ Q&A**（#276888）— 2 loại khác nhau, không gộp trung bình. Profile **L** Dev thường (nhiều REQ/Q&A, không payroll) ≈ **~9′** tới lúc Preview sẵn sàng（#277857, chưa tính phần BA review + sync Q&A rời sang lượt sau ~2′40″）. Mode B REQ **chưa Approved**: **~3′** khi áp trọn vẹn nhiều Q cùng lúc（#272614 Log #3）; mẫu #269855 Log #10 (~57″) **không so sánh được** — chỉ đo đúng bước "áp lại theo 3 comment BA", không phải trọn Mode B.

### Tổng hợp median（từ bảng trên — không thêm mẫu mới）

| Profile / Mode | n (mẫu) | Min | Median (ước) | Max | Ghi chú nguồn |
| -------------- | ------- | --- | ------------ | --- | ------------- |
| Mode A · **M** (Dev) | 2 | ~7′ | **~7′** | ~7′ | #272614, #276997 — có Start/End JST |
| Mode A · **S** (Bug) draft | 2 | ~9′ | **~9–10′** | ~10′ tổng | #273987 draft ~9′; #250743 ~10′ gen+review (BA báo, không tách) |
| Mode A · **L** (Payroll Hướng A, **có Q&A**) | 1 | ~4–5′ | **~4–5′** | ~4–5′ | #276987 — không tính downtime mạng |
| Mode A · **L** (Payroll Hướng A, **không Q&A** — BA lệnh bỏ) | 1 | ~7′51″ | **~7′51″** | ~7′51″ | #276888 Log #11 — khác loại với dòng trên, **không gộp** |
| Mode A · **L** (Dev thường, nhiều REQ/Q&A) | 1 | ~9′05″ | **~9′05″** | ~9′05″ | #277857 Log #8 — Start→Preview OK; phần ghi Q&A lên Sheet tách sang lượt sau (~2′40″, Log #8), **không cộng gộp** vì có khoảng nghỉ giữa 2 lượt |
| Mode B · Dev (chưa Approved, trọn vòng) | 1 | ~3′ | **~3′** | ~3′ | #272614 Log #3 — `Get-Date` |
| Mode B · Dev (chưa Approved, chỉ bước áp revision sau feedback) | 1 | ~57″ | **~57″** | ~57″ | #269855 Log #10 — **không cùng loại** với dòng trên (không đo từ lúc BA gõ lệnh), không gộp median |

*Median với n≤2 = trung bình/điểm giữa của mẫu có sẵn; chưa đủ để suy rộng mọi ticket. Mode B Approved + cột Update: xem `evidence-log.md` Log #2 — **chưa** có stopwatch đủ trong bảng này. Ticket #273969 (nhiều lượt Mode B thật trong phiên 2026-08-25/26) **không có** timing evidence — không có mốc `date`/`Get-Date` nào được ghi lại tại thời điểm làm, không thể bổ sung hồi tố mà không bịa số.*

---

## BA touch time（quan sát BA — chưa đo stopwatch từng ticket）

| Pha | BA quan sát（2026-08-03） |
| --- | ------------------------ |
| Mode A — review sau draft | ~5–10 phút / ticket（skill ổn định） |
| Mode B — apply Q&A | vài phút / lượt |
| Mode B — review sau apply | **~5 phút** / lượt（#272614 BA tự báo 2026-08-21） |

→ Bảng `SKILL.md` dùng **touch time**, không dùng calendar chờ khách trả lời Q&A.
