# Self-check trước khi bàn giao Study / Review VP / Delta

Chạy **sau khi** hoàn thành mode `study`, `review-vp`, hoặc `delta`, **trước khi** báo Done hoặc handoff `viet-viewpoint-testcase`.  
Tick từng mục; Fail → sửa hoặc ghi Blocking.

---

## A. Sau mode `study`

- [ ] Đã chọn đúng mode `study` (không viết Viewpoint/TC trong output).
- [ ] Nếu nguồn Google Sheet: đã đọc [req-sheet-format.md](req-sheet-format.md); có mục **Đoạn gạch bỏ** / **Đoạn màu (update)** (hoặc ghi N/A nếu không phải Sheet).
- [ ] Phạm vi In / Out / Cần BA confirm nằm **đầu** báo cáo.
- [ ] Có IPO (Input / Process / Output) cho từng màn hoặc nhóm chức năng in-scope.
- [ ] Decision Table / State Transition: có nếu applicable, hoặc ghi rõ **N/A + lý do**.
- [ ] Có Regression areas (hoặc “không ảnh hưởng / N/A” có giải thích).
- [ ] Q&A: mỗi câu ghi ai trả lời + **Blocking Có/Không**.
- [ ] Không suy luận business rule / message chưa spec → đã đưa vào Q&A.
- [ ] Đề xuất hướng test dạng bullet — **không** liệt kê TC chi tiết / bảng Viewpoint.
- [ ] Handoff (mục D): Có/Chưa + lý do; skill tiếp theo = `viet-viewpoint-testcase`.
- [ ] Có **Ước lượng thời gian** (Phút tay / skill / tiết kiệm).

---

## B. Sau mode `review-vp`

- [ ] Đã chọn đúng mode `review-vp`.
- [ ] **Không** rewrite bảng Viewpoint trong output.
- [ ] Nếu Sheet: đã xử lý strikethrough / màu update trước khi đối chiếu.
- [ ] Issue list có loại: Logic sai / Thiếu coverage / Mâu thuẫn / Typo / Mơ hồ.
- [ ] Có mục Thiếu so với REQ và Thừa / ngoài phạm vi (hoặc “không có”).
- [ ] Q&A blocking liệt kê rõ; chưa trả lời → kết luận **không** Approve để viết TC.
- [ ] Kết luận: Approve logic / Cần sửa VP / Cần confirm BA.

---

## C. Sau mode `delta`

- [ ] Đã chọn đúng mode `delta` (REQ này **đã** có bản study/review trước — không phải REQ mới hoàn toàn; không chắc → nên chọn `study`).
- [ ] Đã xác định đúng đoạn thay đổi (Sheet: gạch bỏ/màu update theo [req-sheet-format.md](req-sheet-format.md); nguồn khác: đã hỏi user nếu không tự tách được).
- [ ] Chỉ phân tích IPO / Decision Table / State / Regression liên quan đến phần đổi — phần không đổi ghi "giữ nguyên", không phân tích lại toàn bộ.
- [ ] Q&A cũ còn hiệu lực không hỏi lại; chỉ nêu Q&A mới phát sinh từ phần update.
- [ ] Có kết luận mức ảnh hưởng (Nhỏ/Vừa/Lớn) + khuyến nghị có cần chuyển sang `study` đầy đủ không.

---

## D. Chung (mọi mode)

- [ ] Không PII / credential / path máy cá nhân trong báo cáo.
- [ ] Không viết Steps/Expected TC hay bảng `Input \| Output \| Priority` (đó là giai đoạn 2).
- [ ] Cấu trúc khớp [report-templates.md](report-templates.md) A–F; mức chi tiết tham khảo [worked-example.md](worked-example.md). Setup: [setup.md](setup.md).
- [ ] Report depth (`full`/`quick`) đúng [config.md](config.md) mục 3 (kể cả auto-pick quick); `quick` vẫn giữ đủ Q&A và Regression.
- [ ] Có mục **Ước lượng thời gian** (Phút tay / skill / tiết kiệm) theo [config.md](config.md) mục 6.
- [ ] Đã chạy `scripts/validate_report.py` với đúng `--mode` (và `--depth` nếu quick) → **Pass** trước Done.

```bash
python scripts/validate_report.py <file-bao-cao.md> --mode study|review-vp|delta [--depth quick]
```

---

## E. Kết luận self-check

```
Self-check: Pass | Pass with notes | Fail
Mode: study | review-vp | delta
Depth: full | quick
validate_report: Pass | Fail
Fail / notes: [liệt kê]
Next: handoff viet-viewpoint-testcase | chờ BA | sửa báo cáo
```
