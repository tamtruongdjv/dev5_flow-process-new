# Ghi nhận hiệu quả (impact log) — drjoy-ticket-requirements

**Phương pháp đo (đọc trước khi dùng số dưới đây):**

| Thành phần | Cách lấy |
| ---------- | -------- |
| Agent wall-clock | Timestamp Start→End trong transcript hoặc `Get-Date` phiên (`timing-log.md`) |
| BA review (touch) | BA tự báo sau khi xem preview/Sheet — **không** gộp thời gian chờ khách |
| Làm tay (baseline) | Ước lượng nội bộ BA trước khi có skill — **~2–3 giờ** Mode A M, **~30–60 phút** Bug S |
| Tiết kiệm/ticket | Baseline − agent − BA review (xem phép tính mẫu §dưới) |
| Verify output | `validate_*.py` PASS + sync in `da doc lai Sheet — khop` + `evidence-log.md` |

**Nguồn:** tác giả/BA + số đo phiên thật — **CHƯA audit độc lập bên thứ ba**. Reviewer có thể áp hệ số an toàn 0.7–0.85 nếu cần.

## Số liệu đã có (cập nhật 2026-08-27)

| Pha | Agent (wall-clock) | BA review (touch time) | Ticket mẫu |
| --- | ------------------ | ---------------------- | ---------- |
| Mode A — Profile **M** (Dev) | **~7 phút** | ~5–10 phút (quan sát BA) | #272614, #276997 |
| Mode A — Profile **S** (Bug) | **~9 phút** draft (#273987) · **~10 phút** gen+review (#250743) | **~15–20 phút** (#273987, 3 vòng) · **~10 phút** tổng (#250743, BA báo) | #273987 Log #6 · #250743 Log #7 |
| Mode A — Profile **L** (Payroll Hướng A, có Q&A) | **~4–5 phút** | 1 vòng sửa format REQ | #276987 (ticket test — xem `fail-cases.md` FC-09) |
| Mode A — Profile **L** (Payroll Hướng A, không Q&A — BA lệnh bỏ) | **~7 phút 51 giây** | 1 vòng (bỏ Q&A khỏi preview) | #276888 Log #11 (ticket thật) |
| Mode A — Profile **L** (Dev thường, nhiều REQ/Q&A) | **~9 phút 05 giây** tới Preview | chưa đo tách riêng | #277857 Log #8 |
| Mode B — REQ chưa Approved, Q một phần Done | **~3 phút** | **~5 phút** (BA tự báo) | #272614 Log #3 |
| Mode B — REQ chưa Approved, chỉ bước áp revision sau feedback | **~57 giây** | không đo được (phía BA) | #269855 Log #10 |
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
2. ~~Thêm **≥2 ticket Mode A S/M** có Start/End~~ — **đã có:** #272614, #276997 (M), #273987 (S Bug), #276987/#276888 (L).
3. ~~Thêm nhánh **Bug** Mode A~~ — **đã có:** Log #6 (#273987).
4. (Tùy chọn) Backfill **Mode B timing** stopwatch đủ cho #273663 — **REQ Approved + cột Update vẫn chỉ 1 mẫu, guard thực chặn 1 vi phạm vẫn chỉ có kịch bản dựng tay** — gap lớn nhất hiện tại, cần ticket thật tiếp theo.
5. ~~Thêm **Preview Gate có vòng sửa BA** làm evidence~~ — **đã có:** #269855 Log #10 (1 vòng sửa 3 điểm câu chữ sau preview).
6. ~~Đóng gói local~~ — **đã có** `drjoy-ticket-requirements.skill` + sync các bản copy (2026-08-21). ~~Generalize sync~~ — **đã có**: bỏ `TICKETS` hardcode; dùng `docs/tickets/{id}/sheet.json`. Còn: PR hub + `MEMBERS.md`.
7. ~~Bảng min/median/max~~ — **đã có** trong `timing-log.md` §Tổng hợp median (cập nhật 2026-08-27 tới Log #11; n nhỏ; cập nhật khi có mẫu mới).
8. ~~Checklist handoff + examples + `run_all_tests.py`~~ — **đã có** (P0 additive 2026-08-21; không đổi rule Mode A/B).
9. **Chưa có evidence timing cho ticket #273969** (nhiều lượt Mode B thật, phiên 2026-08-25/26) — không có mốc `date`/`Get-Date` ghi lại tại thời điểm làm, không backfill hồi tố được. Với ticket có nhiều lượt sửa tương tự sau này: nhớ chạy `date`/`Get-Date` **trước khi bắt đầu** mỗi lượt, kể cả khi BA chưa yêu cầu đo — tránh lặp lại thiếu sót này.

## Lịch sử ticket thật (rút gọn)

| Ticket | Mode | Ghi chú |
| ------ | ---- | ------- |
| #272614 | A + B | timing đầy đủ; Log #3 Mode B; 1 vòng BA sửa format REQ |
| #273987 | A (Bug test) | Log #6; clone #258633; 3 vòng BA; `bug-template.md` |
| #250743 | A (Bug prod) | Log #7; ticket thật; 1.1+1.2+**1.3**; ~10′ gen+review (BA báo); rule `insert_sheet_rows` |
| #276987 | A (Payroll L, **ticket test**) | Không còn Log riêng — xem `fail-cases.md` FC-09; đã bị #276888 thay thế |
| #276888 | A (Payroll L, ticket thật) | Log #11; không Q&A theo lệnh BA; ~7′51″ |
| #276997 | A (M, ticket test) | Log #5; điều tra sạch + Preview Gate; 0 vòng sau OK |
| #277857 | A (L, ticket test) | Log #8/#9; 8 REQ + 10 Q&A; 2 lượt tách rời (draft + sync Q&A hôm sau) |
| #269855 | A + B | Log #1 (B đầu), Log #10 (Mode B nhiều vòng 追記 + revision BA) |
| #273663 | B | Log #2 — REQ Approved + cột Update; guard thực chặn vẫn chỉ kịch bản dựng tay |
| #273969 | B (nhiều lượt) | **Không có timing evidence** — thiếu mốc đo tại thời điểm làm |
