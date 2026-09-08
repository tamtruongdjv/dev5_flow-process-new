# Worked example (ẩn danh)

Ví dụ minh họa end-to-end giai đoạn 1.  
Dữ liệu **giả** — module mẫu `AT00XX`, không dùng ticket/PII/khách hàng thật.

**Feature mẫu:** Setting — checkbox “Bắt buộc nhập comment” khi lưu (áp dụng một số loại request); export/import CSV cột flag.

---

## 1. Mode `study` — báo cáo bóc tách (rút gọn đầy đủ mục A–D)

### 0. Format REQ (Google Sheet) — nếu có

| Loại | Nội dung ngắn |
|------|----------------|
| Đoạn gạch bỏ | “Áp dụng mọi loại request” — đã hủy |
| Đoạn màu (update) | “Chỉ áp dụng overtime (残業)” — ưu tiên đối chiếu |

### 1. Tóm tắt & Happy Path

Admin bật checkbox trên Setting → Save → khi tạo/sửa request overtime, hệ thống bắt buộc nhập comment trước khi lưu thành công. Export CSV phản ánh flag `あり`/`なし`; Import áp dụng lại setting.

**Meta:** `Mode: study` · `depth: full`

### 2. Phạm vi

| | |
|--|--|
| **In scope** | Màn Setting (checkbox); validate comment khi ON; export/import CSV cột flag |
| **Out of scope** | Màn end-user tạo request OT chi tiết (ngoài setting) |
| **Cần BA confirm** | CSV bản cũ thiếu cột flag → fail hay bỏ qua? |

### 3. IPO List

| Màn / nhóm | Input | Process | Output |
|------------|-------|---------|--------|
| Setting | Checkbox “Bắt buộc nhập comment”; nút Save | Persist flag; validate quyền Setting | Toast save OK; checkbox giữ trạng thái |
| Lưu request (OT, khi flag ON) | Comment (bắt buộc) | Validate required; message lỗi nếu trống | Lưu OK / block + error UI |
| Export CSV | Nút Export | Ghi cột B = `あり` nếu ON, `なし` nếu OFF | File CSV tải về |
| Import CSV | File CSV cột B | Map `あり`/`なし` → checkbox; reject giá trị khác | Checkbox cập nhật / error |

### 4. Regression areas

- Export/import CSV format cũ (thiếu cột B).
- Request non-OT: không áp dụng bắt buộc comment (theo đoạn update).
- User không quyền Setting: không sửa được checkbox.

### 5. Crucial Q&A

| # | Câu hỏi | Ai | Blocking? |
|---|---------|-----|-----------|
| Q1 | CSV cũ thiếu cột flag → import fail hay giữ setting cũ? | BA/Dev | Có |
| Q2 | Sai thứ tự cột nhưng đủ header → pass? | Dev | Có |
| Q3 | Message lỗi khi thiếu comment — text JP exact? | BA/Dev | Không (có thể TBD expected) |

### 6. Đề xuất hướng test (không liệt kê TC)

- Happy: bật/tắt checkbox; lưu OT có/không comment.
- Neg: import giá trị invalid; user không quyền.
- Regression: CSV cũ; non-OT không bị bắt comment.
- Edge: comment chỉ space; chuỗi rất dài.

### 7. Ước lượng thời gian

```
Phút (tay):   60
Phút (skill): 20
Tiết kiệm:    40  (~ baseline study/full — config.md mục 6)
```

### Handoff (mục D)

```
Mode: study
Depth: full
validate_report: Pass
Sẵn sàng viết Viewpoint/TC: Chưa — còn Q1, Q2 blocking
Skill tiếp theo: viet-viewpoint-testcase
Input đã chốt: Happy path Setting; in/out scope; IPO 4 nhóm; non-OT không enforce (theo đoạn màu)
```

---

## 2. Mode `review-vp` — mẫu issue list (mục E)

**Giả định:** đã có bảng Viewpoint từ tester; đối chiếu REQ `AT00XX` (ẩn danh).

### 0. Format REQ

- Đoạn gạch bỏ: áp dụng mọi jobtype — **bỏ**.
- Đoạn màu: chỉ 残業 — **ưu tiên**.

### 1. Tóm tắt

Viewpoint cover Setting + CSV; thiếu nhánh non-OT và một số biên import.

### 2. Issue list

| # | Dòng VP / nhóm | Loại | Mô tả issue | Cần confirm |
|---|----------------|------|-------------|-------------|
| 1 | Export CSV | Thiếu coverage | Chưa có dòng non-OT / ngoài overtime → không enforce comment | BA |
| 2 | Import invalid | Thiếu coverage | Chưa cover cột B giá trị khác `あり`/`なし` | — |
| 3 | Header OFF | Typo / mơ hồ | Output ghi “header đúng” — không quan sát được | — |
| 4 | Permission | Thiếu coverage | Chưa có dòng user không quyền Setting | — |

### 3. Thiếu so với REQ

- Non-OT không bắt comment (đoạn update).
- Import file thiếu cột / rỗng.

### 4. Thừa / ngoài phạm vi

- Không phát hiện dòng VP ngoài scope OT request màn end-user.

### 5. Q&A blocking

- Trùng Q1/Q2 ở báo cáo study — chưa answer thì **không** handoff viết TC.

### 6. Kết luận

**Cần sửa VP** (bổ sung coverage) + **Cần confirm BA** (Q1/Q2) trước khi chuyển `viet-viewpoint-testcase`.

### 7. Ước lượng thời gian

```
Phút (tay):   45
Phút (skill): 15
Tiết kiệm:    30  (~ baseline review-vp/full)
```

---

## 3. Mode `delta` — mẫu Delta Report rút gọn (mục F)

**Giả định:** đã có báo cáo study `AT00XX` ở mục 1. Nay BA sửa thêm: message lỗi khi thiếu comment đổi từ tiếng Anh sang tiếng Nhật (「コメントを入力してください」); các phần khác giữ nguyên.

### 0. Tham chiếu bản trước

Báo cáo study `AT00XX` (mục 1 ở trên).

### 1–2. Format REQ & phần bị ảnh hưởng

| Loại | Nội dung |
|------|----------|
| Đoạn màu (update) | Message lỗi đổi English → 「コメントを入力してください」 |
| Phần giữ nguyên | Toàn bộ IPO, Decision Table, Regression areas ở báo cáo study trước — không phân tích lại |

Chỉ 1 dòng IPO bị chạm: "Lưu request (OT, khi flag ON)" — cột Output (message lỗi) đổi nội dung; hành vi validate (bắt buộc/không) không đổi.

### 3. Regression phát sinh thêm

Không phát sinh thêm — chỉ đổi text hiển thị, không đổi luồng hay dữ liệu lưu.

### 4. Q&A mới

Q1/Q2 (CSV cột flag) ở báo cáo study trước **vẫn giữ nguyên hiệu lực**, không hỏi lại. Q&A mới: message tiếng Nhật cần đúng encoding nào khi hiển thị trên môi trường cũ (Blocking: Không — Dev có thể trả lời sau).

### 5. Kết luận

**Ảnh hưởng Nhỏ** — chỉ đổi nội dung message lỗi, không cần chuyển sang `study` lại toàn bộ; có thể chuyển thẳng `viet-viewpoint-testcase` để cập nhật dòng Viewpoint tương ứng nếu cần.

### 6. Ước lượng thời gian

```
Phút (tay):   40  (nếu study lại full)
Phút (skill): 10  (delta)
Tiết kiệm:    30  (~ baseline delta)
```

## 4. Cách dùng example

- Bám cấu trúc mục A–E, G trong [report-templates.md](report-templates.md).
- Không copy nghiệp vụ vào ticket thật — chỉ lấy **format** và mức chi tiết.
- Trước khi Done: chạy `python scripts/validate_report.py <file.md> --mode …` rồi [self-check.md](self-check.md).
