# Ghi nhận hiệu quả (impact log) — drjoy-ticket-requirements

**Nguồn:** tác giả/BA sử dụng skill tự báo cáo + số đo phiên thật (`timing-log.md`, `evidence-log.md`) — **CHƯA audit độc lập bên thứ ba**. Coi là ước lượng có cơ sở theo rubric `skill-review`; người chấm có thể áp hệ số an toàn.

## Số liệu đã có (2026-08-21)

| Pha | Agent (wall-clock) | BA review (touch time) | Ticket mẫu |
| --- | ------------------ | ---------------------- | ---------- |
| Mode A — Profile **M** (Dev) | **~7 phút** | ~5–10 phút (quan sát BA) | #272614, #276997 |
| Mode A — Profile **S** (Bug) | **~9 phút** draft (#273987) · **~10 phút** gen+review (#250743) | **~15–20 phút** (#273987, 3 vòng) · **~10 phút** tổng (#250743, BA báo) | #273987 Log #6 · #250743 Log #7 |
| Mode A — Profile **L** (Payroll Hướng A) | **~4–5 phút** | 1 vòng sửa format REQ | #276987 Log #4 |
| Mode B — REQ chưa Approved, Q một phần Done | **~3 phút** | **~5 phút** (BA tự báo) | #272614 Log #3 |
| Mode B — REQ Approved + cột Update | vài phút (chưa đo stopwatch đủ) | chưa đo đủ | #273663 Log #2 |

**Làm tay ước lượng (không skill):** ticket Dev profile M có slide/SRS → **~2–3 giờ** draft REQ + Q&A JP + sync Sheet (BA nội bộ ước lượng). Bug profile S → **~30–60 phút** soạn 1.1+1.2+2 + layout Sheet.

## Phép tính mẫu (Profile M — steady state)

```
Tiết kiệm/ticket Mode A ≈ 150 phút (làm tay) − 7 phút (agent) − 8 phút (BA review) ≈ 135 phút/ticket
Tiết kiệm/ticket Mode B (1 lượt Q&A) ≈ 30 phút (sửa tay REQ) − 3 phút (agent) − 5 phút (BA review) ≈ 22 phút/lượt
```

**Tần suất (BA xác nhận 2026-08-21, cập nhật sau rà soát tháng gần đây):** **3–12 ticket Dev Attendance/tháng** — tháng ít **~3–4**, tháng nhiều **~11–12**. Trung vị ước lượng (midpoint khoảng): **~7–8 ticket/tháng**. Có ticket nhỏ/vừa/lớn; ticket lớn có thể kéo dài nhiều tháng — **chỉ tính touch time Mode A/B từng lượt**, không gộp calendar chờ khách.

```
Tiết kiệm/tháng Mode A (135 phút/ticket × số ticket Mode A mới trong tháng):
  Tháng ít  (3–4 ticket)  ≈ 6.8–9.0 giờ/tháng
  Trung vị  (~7.5 ticket) ≈ 16.9 giờ/tháng
  Tháng nhiều (11–12 ticket) ≈ 24.8–27.0 giờ/tháng
```

*Ghi chú:* con số trên giả định mỗi ticket trong tháng đều cần **1 lượt Mode A** (gen REQ lần đầu). Thực tế tháng nhiều ticket có thể gồm cả ticket đang Mode B / ticket kéo từ tháng trước — khi chấm điểm dùng **khoảng** trên, không coi 12 ticket = 12× Mode A đầy đủ nếu chưa đo.

Out of scope TG: thời gian chờ khách trả lời Q&A (ngày–tuần).

## Việc còn lại trước khi nộp hub

1. ~~Điền tần suất ticket/tháng~~ — **đã có:** 3–12 Dev/tháng (xem trên).
2. ~~Thêm **≥2 ticket Mode A S/M** có Start/End~~ — **đã có:** #272614, #276997 (M), #273987 (S Bug), #276987 (L).
3. ~~Thêm nhánh **Bug** Mode A~~ — **đã có:** Log #6 (#273987).
4. (Tùy chọn) Backfill **Mode B timing** stopwatch đủ cho #273663.
5. (Tùy chọn) Thêm **Preview Gate có vòng sửa BA** làm evidence (hiện #276997 = 0 vòng sau OK).
6. ~~Đóng gói local~~ — **đã có** `drjoy-ticket-requirements.skill` + sync `skill-package/` + `roles/comtor-ba/hang.pham/` (2026-08-21). Còn: generalize sync script nếu còn hardcode; PR hub + `MEMBERS.md`.
7. Sau ≥5 ticket timing sạch → tính lại min/max/median — **đủ 5 mẫu Mode A** (#272614, #273987, #276987, #276997 + pilot); median agent Mode A M ≈ **~7 phút**.

## Lịch sử ticket thật (rút gọn)

| Ticket | Mode | Ghi chú |
| ------ | ---- | ------- |
| #272614 | A + B | timing đầy đủ; Log #3 Mode B; 1 vòng BA sửa format REQ |
| #273987 | A (Bug test) | Log #6; clone #258633; 3 vòng BA; `bug-template.md` |
| #250743 | A (Bug prod) | Log #7; ticket thật; 1.1+1.2+**1.3**; ~10′ gen+review (BA báo); rule `insert_sheet_rows` |
| #276987 | A (Payroll L) | Log #4; 1 vòng sửa format Hướng A |
| #276997 | A (M) | Log #5; điều tra sạch + Preview Gate; 0 vòng sau OK |
| #269855, #273663, #273969 | A/B (artifact) | timing một phần — backfill nếu cần |
| #269855, #273663 | B | evidence-log Log #1, #2 |
