# Web ↔ Mobile mapping (Attendance)

> Nguồn master (Google Sheet) — **đọc live mỗi lần phân tích ticket**:  
> https://docs.google.com/spreadsheets/d/1HGebVwdVWZqATRCAI1flk08__jgbB5PadlGwjNXnsyU/edit?gid=1978337948#gid=1978337948  
> Sheet: `各機能担当チーム詳細_Màn hình phụ trách`  
> File `web-mobile-mapping.md` này = quy tắc + bảng cặp hay dùng（tham chiếu nhanh）. **Ưu tiên Sheet live** khi lệch với file.

---

## Quy tắc dùng khi gen REQ (bắt buộc)

0. **Tra bảng mapping (file này hoặc Sheet master) TRƯỚC khi code-search Mobile, không phải sau.** Nếu ticket có nhắc「モバイル」/"Mobile" và code-search không tìm thấy màn hình tương ứng trong các repo đã clone — **đây không phải bằng chứng "không có Mobile"**, chỉ là dấu hiệu code UI mobile nằm ở repo native app (thường không được clone). Luôn tra bảng mapping trước, chỉ kết luận "không có Mobile" khi mapping cũng trống (BA review 2026-08-15, lỗi thật #269855: code-search chỉ thấy API push-notification ở `service-mobile-front`, kết luận nhầm "không có Mobile riêng" trong khi mapping đã chốt sẵn AT0001 ↔ AP9014).

1. **Ticket tách rõ Web / Mobile** (subject, Description, Epic/child, hoặc BA nói rõ chỉ Web hoặc chỉ Mobile)  
   → Chỉ viết REQ đúng phạm vi ticket. **Không** ép thêm phía còn lại.

2. **Ticket chỉ nhắc Web** (AT00xx) và **không** tách rõ Mobile  
   → Tra bảng mapping bên dưới (và Sheet master nếu thiếu).  
   - Có cặp Mobile tương ứng **và** thay đổi **có thể** ảnh hưởng Mobile → **ghi thêm REQ Mobile** (hoặc bullet Mobile trong cùng REQ) + ghi `meta.md` / `qa-proposed.md`: có thể tách ticket Mobile sau.  
   - Mapping trống / chỉ Web → **không** bịa Mobile.

3. **Ticket chỉ nhắc Mobile** (AP90xx) và không tách rõ Web  
   → Đối xứng: tra Web tương ứng; nếu ảnh hưởng → ghi thêm Web trong REQ + `meta.md`.

4. **Không chắc ảnh hưởng Mobile/Web**  
   → Không bịa REQ; ghi **`meta.md`** hỏi BA / hoặc 1 câu Q&A `2b` nếu cần khách JP.

5. **Ghi đè / cập nhật** REQ hoặc dữ liệu đã có liên quan mapping: nếu **không chắc** → **confirm BA** trước（tránh ghi đè nhầm）.

6. Handoff: REQ Mobile/Web đã ghi trong bảng; note “tách ticket sau” chỉ ở `meta.md` / `qa-proposed.md`.

---

## Cột Sheet master

| Cột (khoảng) | Ý nghĩa |
| ------------ | ------- |
| WEB | Màn web chính (AT00xx, …) |
| MH con (Web) | Tab / màn con web |
| MOBILE | Màn mobile chính (AP90xx, …) |
| MH con (Mobile) | Màn / tab con mobile |
| CHỨC NĂNG / JP | Tên chức năng |
| Cụm chức năng | Nhóm (Request, timesheet, …) |

---

## Bảng cặp Web ↔ Mobile (đã chốt từ Sheet — dùng thường xuyên)

| Web | Mobile | Ghi chú ngắn |
| --- | ------ | ------------ |
| AT0024 | AP9005 | Tạo request nghỉ / 申請 |
| AT0021 | AP9006 | Quản lý request / 申請の承認状況 |
| AT0022（các tab） | AP9007 | Phê duyệt / 承認 |
| （search / chi tiết request） | AP9008～AP9013 | Search / chi tiết / xử lý request |
| AT0001 | AP9001, AP9014 | Timesheet / hiển thị quỹ & OT |
| AT0002 | AP9002 | Tình trạng chấm công theo ngày |
| AT0023 | AP9003 | Sửa chấm công / 打刻修正・申請 |
| AT0062（chi tiết subjob） | AP9016 | Chi tiết công việc phụ theo ngày |

Nhiều màn **chỉ Web** (vd. AT0049, AT0029, AT0059/AT0060, setting…) — không ép Mobile nếu cột MOBILE trống trên Sheet.

---

## Cách ghi trong REQ

- Tên màn: **JP（VN）** + mã màn nếu cần（AT0024 / AP9005）.
- Bullet tách Web / Mobile khi cùng một REQ ảnh hưởng cả hai; hoặc REQ riêng `REQ-M-…` nếu BA muốn tách sau.
- Không jargon kỹ thuật trong Description giao VN.
