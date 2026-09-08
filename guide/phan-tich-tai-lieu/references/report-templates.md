# Mẫu báo cáo Study / Review VP / Delta

Dùng khi xuất kết quả mode `study`, `review-vp`, hoặc `delta`. **Study Report ONLY** — không viết Viewpoint/TC.

Thứ tự mục: **A → B → C → D → E → F**.

| Mode | Dùng mục |
|------|----------|
| `study` | A (+ B/C nếu applicable) + D |
| `review-vp` | E (+ D nếu handoff) |
| `delta` | F (+ D nếu handoff) |

Mẫu đầy đủ (ẩn danh): [worked-example.md](worked-example.md).

## A. Báo cáo Bóc tách Yêu cầu (mode `study`)

0. **Meta** — `Mode: study` · `depth: full|quick` (xem [config.md](config.md) mục 3)
1. Tóm tắt & Happy Path
2. Phạm vi — In / Out / Cần BA confirm
3. IPO List
4. Regression areas
5. Crucial Q&A for BA/PO/Dev
6. Đề xuất hướng test (không liệt kê TC)
7. **Ước lượng thời gian** — bắt buộc (baseline [config.md](config.md) mục 6):

```
Phút (tay):   [số]
Phút (skill): [số]
Tiết kiệm:    [số]  (~ baseline mode/depth)
```

Nếu nguồn Google Sheet: liệt kê ngắn **「Đoạn gạch bỏ」** và **「Đoạn màu (update)」** trước IPO (xem [req-sheet-format.md](req-sheet-format.md)).

## B. Bảng Quyết định (khi applicable)

| Điều kiện 1 | Điều kiện 2 | ... | Kết quả mong muốn | Ghi chú / cần confirm |

## C. Bảng Trạng thái (khi applicable)

| Trạng thái hiện tại | Hành động | Trạng thái tiếp theo | Luồng SAI / bị chặn |

## D. Handoff sang giai đoạn 2

```
Mode: study | review-vp | delta
Depth: full | quick
validate_report: Pass | Fail
Sẵn sàng viết Viewpoint/TC: [Có / Chưa — còn Q&A blocking]
Handoff Có khi: happy path + phạm vi + IPO chính đã rõ; Q&A blocking đã có answer; không còn mâu thuẫn REQ vs UI; validate_report Pass.
Skill tiếp theo: viet-viewpoint-testcase
Input đã chốt cho TC: [bullet list spec đã xác nhận]
```

## E. Review Viewpoint vs REQ — logic (mode `review-vp`)

**Không** rewrite bảng Viewpoint.

0. **Meta** — `Mode: review-vp` · `depth: full|quick`
0b. **Format REQ (nếu Google Sheet)** — [req-sheet-format.md](req-sheet-format.md); nêu ngắn Đoạn gạch bỏ / Đoạn màu (update) trước các mục dưới.
1. **Tóm tắt** — phạm vi Viewpoint vs REQ; version/ngày nếu có.
2. **Issue list** — bảng hoặc bullet:

| # | Dòng VP / nhóm | Loại | Mô tả issue | Cần confirm |
|---|----------------|------|-------------|-------------|
| | | Logic sai / Thiếu coverage / Mâu thuẫn REQ / Typo / Mơ hồ | | BA/PO/Dev |

3. **Thiếu so với REQ** — hành vi spec có nhưng Viewpoint chưa cover.
4. **Thừa / ngoài phạm vi** — dòng VP không có trong spec hoặc out of scope.
5. **Q&A blocking** — chưa trả lời thì chưa handoff viết TC.
6. **Kết luận** — Approve logic / Cần sửa VP / Cần confirm BA trước.
7. **Ước lượng thời gian** — bắt buộc (baseline [config.md](config.md) mục 6).

Sau khi logic OK → chuyển `viet-viewpoint-testcase` để review format hoặc viết TC.

## F. Delta Report (mode `delta`)

Ngắn gọn — **chỉ phần thay đổi**, không lặp lại nội dung báo cáo study/review trước.

0. **Meta** — `Mode: delta`
1. **Tham chiếu bản trước** — ngày/tên báo cáo study hoặc review-vp trước đó (nếu không có báo cáo file, ghi rõ "theo hiểu biết trước của tester").
2. **Format REQ (nếu Sheet)** — Đoạn gạch bỏ / Đoạn màu (update), xem [req-sheet-format.md](req-sheet-format.md).
3. **Phần bị ảnh hưởng** — IPO / Decision Table / State chạm vào đoạn update (chỉ liệt kê phần đổi); phần còn lại ghi "giữ nguyên so với bản trước".
4. **Regression phát sinh thêm** — do riêng đoạn update kéo theo.
5. **Q&A mới** — Q&A cũ còn hiệu lực → ghi "giữ nguyên, xem báo cáo trước", không lặp lại.
6. **Kết luận** — mức ảnh hưởng: Nhỏ / Vừa / Lớn; nếu Lớn → khuyến nghị chuyển hẳn sang mode `study` full lại.
7. **Ước lượng thời gian** — bắt buộc (baseline delta trong [config.md](config.md) mục 6).
