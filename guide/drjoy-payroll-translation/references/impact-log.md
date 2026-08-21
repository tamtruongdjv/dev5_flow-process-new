# Ghi nhận hiệu quả (impact log)

**Nguồn**: tác giả/BA sử dụng skill này tự báo cáo (2026-08-20) — **CHƯA có công cụ time-tracking tự
động, chưa có log chi tiết theo từng ticket, chưa qua audit độc lập của bên thứ ba**. Khi chấm điểm
tiêu chí "Tiết kiệm thời gian" theo `skill-review`, coi đây là ước lượng có cơ sở (author-reported
estimate) — đúng phương pháp rubric cho phép ("(số phút làm tay − số phút dùng skill) × tần suất, ghi
rõ phép tính"), nhưng KHÔNG coi là bằng chứng đã kiểm chứng khách quan ở mức tối đa. Người chấm độc lập
nên áp dụng hệ số an toàn (discount) khi dùng số liệu ở đây, không lấy nguyên 100%.

## Số liệu tự báo cáo (2026-08-20)

- **Tần suất sử dụng**: 3-6 ticket tính lương/tháng (dịch để cố định hoặc để estimate công số).
- **Thời gian làm tay** (không dùng skill), không tính thời gian tạo Q&A (việc này vẫn phải làm dù có
  skill hay không, không phải phần skill thay thế):
  - Ticket đơn giản: ~4 giờ.
  - Ticket nhiều data/logic phức tạp: ~8 giờ.
- **Thời gian dùng skill**: ~30 phút gen ban đầu + ~20-30 phút review/sửa tay = **~50-60 phút/ticket**.
- **Số vòng sửa tay**: theo tác giả, thường **1 lượt review tổng hợp** của BA (BA đọc 1 lần, gom hết các
  điểm cần sửa thành 1 lượt phản hồi) — **khác với số "vòng phản hồi" ghi trong `changelog.md` Ticket #3
  (ghi nhận 4 vòng)**, vốn đếm theo số LƯỢT TRAO ĐỔI trong 1 phiên làm việc, không phải số lần BA phải mở
  file lại để review từ đầu. 2 cách đếm khác nhau — người chấm độc lập nên ưu tiên đọc trực tiếp
  `changelog.md` Ticket #3 để tự đánh giá mức độ nghiêm trọng của các điểm sửa đó (đa số là gloss/format/
  scope, không phải sai nghiệp vụ), thay vì chỉ dựa vào số ở đây.

## Phép tính (theo đúng công thức rubric `skill-review`)

```
Tiết kiệm/ticket ≈ 6h (trung bình 4h-8h) − 1h (dùng skill) ≈ 5h/ticket
Tiết kiệm/tháng  ≈ 5h × 4.5 (trung vị 3-6 ticket/tháng) ≈ 22.5h/tháng
```

## Lịch sử 3 ticket thật đã dịch — tái dựng lại từ nội dung đã trao đổi (2026-08-20)

**Giới hạn thật của bảng này**: không có timestamp tách riêng gen-time/review-time cho Ticket #1/#2
(không track lúc đó, và hội thoại đã qua 1 lần compact nên không phục hồi được đồng hồ chính xác). Cột
"Thời gian BA review" chỉ điền khi có 1 câu BA đã nói rõ ràng trong hội thoại (trích lại, không suy
diễn) — còn lại để trống, ghi "không có số liệu", **không bịa số cho đủ bảng**.

| Ticket | Độ phức tạp | Số vòng phản hồi | Loại lỗi cần sửa | Thời gian BA review (thật, nếu có) | Ghi chú |
|---|---|---|---|---|---|
| #1 | Không rõ số item chính xác | Nhiều vòng | Không phân loại lại được | Không có số liệu | **Không nên dùng làm mẫu đại diện** — ticket này vừa dịch vừa dùng để ĐÚC KẾT rule ban đầu (rule chưa ổn định lúc đó), khác bản chất với "dùng 1 skill đã hoàn thiện" |
| #2 | 143 item (sheet Hạng mục tính lương) — độ phức tạp cao | Nhiều vòng | Có ít nhất 3 lỗi DATA THẬT (không chỉ cosmetic): lệch dòng do ghi 143 item liên tiếp, lỗi gõ dấu lặp lại, sai phân loại cột Đơn vị (単位) | Không có số liệu tổng; chỉ có 1 câu BA nói "~5 phút" cho ĐÚNG 1 yêu cầu sửa nhỏ cuối cùng (thêm bold từng phần) — **không đại diện cho toàn bộ thời gian review ticket này**, BA đã tự đính chính lúc đó | Ticket đầu tiên dùng rule đã tách ra JSON (`references/rules/*.json`) |
| #3 | 19 item × 2 sheet + 31 category + 1 bảng pattern | 4 lượt trao đổi (BA: về bản chất là 1 lượt review tổng hợp — xem mục trên) | Đa số cosmetic/format/phạm vi áp dụng (gloss Workform, viền bảng, căn giữa header, ngoại lệ Summary) — không có lỗi nghiệp vụ nghiêm trọng ở phần BA phải chỉ ra; có 1 lỗi data thật (sai mã hệ số OT `週十時間超`→`週40時間超`) nhưng agent tự phát hiện+sửa TRƯỚC khi báo BA, không tính vào phần "BA phải sửa" | Vòng đầu: BA xác nhận trực tiếp **"~10 phút"** | Ticket đầu tiên chạy sau khi rule + validator đã ổn định |

**Nhận xét khách quan có thể rút ra** (không cần thêm số liệu mới): xu hướng từ #2 → #3 là lỗi cần BA
sửa chuyển từ **lỗi data thật** (ảnh hưởng độ chính xác) sang **lỗi cosmetic/phạm vi áp dụng** (không
ảnh hưởng độ chính xác dữ liệu) — đây là 1 tín hiệu tích cực thật, có thể trích trong report thay cho
câu tự báo cáo chung "ít lỗi nghiêm trọng". Nhưng vẫn KHÔNG thay được số liệu thời gian còn thiếu.

## Cách audit độc lập từ ticket tiếp theo (khuyến nghị)

1. Ghi 1 dòng log mỗi ticket thật: ngày, độ phức tạp (đơn giản/phức tạp), thời gian gen, thời gian
   review, số điểm BA phải sửa (kèm mức nghiêm trọng: cosmetic/logic/nghiêm trọng).
2. Sau 5-10 ticket có log thật, tính lại trung bình thật thay vì ước lượng miệng.
3. Đối chiếu số "vòng sửa" theo đúng 1 định nghĩa thống nhất (ví dụ: tính theo số điểm sửa, không tính
   theo số lượt trao đổi) để tránh lệch cách hiểu như ở Ticket #3.

| Ticket | Ngày | Độ phức tạp | Thời gian gen (skill) | Thời gian review (BA) | Số điểm sửa | Mức nghiêm trọng |
|---|---|---|---|---|---|---|
| #4 | 2026-08-20 | 2 sheet (Điều kiện chung 31 category + Hạng mục tính lương 13 item, không có Bảng pattern) — phát sinh 1 cột mới chưa từng gặp (対象/"Đối tượng áp dụng") | Lần gen đầu ~1h20 **không dùng được** (bị hit usage limit giữa lúc làm). Chi tiết đầy đủ các vòng sửa sau review: xem mục "Ticket #4 — chi tiết theo vòng" ngay dưới bảng này | 10 phút (BA tự báo, vòng review đầu) | 17 điểm tổng cộng qua 3 vòng review (13 + 2 + 2, xem chi tiết) | Chủ yếu cosmetic/thuật ngữ chuẩn hoá, không sai số liệu/logic nghiệp vụ. 1 điểm bị đổi qua đổi lại rồi đính chính (WTT/WKTT) — xem `changelog.md` |
| #5 | | | | | | |

### Ticket #4 — chi tiết theo vòng (đo bằng lệnh `date`, không dùng công cụ đo giờ độc lập)

**Phương pháp đo (đọc trước khi dùng số dưới đây để chấm điểm)**: mỗi mốc là kết quả thật của 1 lệnh
`date` gọi trực tiếp trong phiên làm việc — không phải số ước lượng/suy diễn. Khoảng cách giữa 2 mốc
là **tổng thời gian trôi qua thực tế** giữa lúc bắt đầu và lúc kết thúc 1 khối công việc liên tục
(không có khoảng dừng chờ user ở giữa) — bao gồm cả thời gian agent suy luận/sinh phản hồi giữa các
lệnh gọi tool, không chỉ thời gian gõ lệnh. Với 1 phiên gồm vài chục lệnh gọi tool liên tiếp (đọc file,
sửa nhiều ô sheet, chạy validator nhiều lần, đồng bộ file, rebuild zip...), tổng thời gian có thể DÀI
HƠN cảm nhận chủ quan của người chỉ đọc bản tóm tắt cuối cùng — đây là khoảng cách giữa "tổng thời gian
xử lý thật" và "thời gian có vẻ như đã trôi qua khi đọc lại kết quả", không phải sai số đo. Không có
công cụ độc lập nào khác trong phiên này để đối chiếu lại 2 mốc đã ghi, nên coi các số dưới đây là
**số đo thật nhưng chưa qua audit bên thứ 3** (giống toàn bộ phần còn lại của file này).

| Vòng | Bắt đầu | Kết thúc | Thời gian | Nội dung chính |
|---|---|---|---|---|
| Review 1 (BA) | — | — | 10 phút (BA tự báo) | Phát hiện 13 điểm: 2 lỗi format (Summary center nhầm; title bị ẩn chữ) + 11 điểm từ vựng/văn phong |
| Sửa vòng 2 (skill) | 15:30:18 | 15:47:31 | 17 phút | Sửa 15 ô trên Google Sheet + thêm 15 entry `vocabulary.json` + sửa 1 entry sai giá trị + sửa `format_rules.json`/`validate_format_snapshot.py` + cập nhật fixture/test + đồng bộ `skill-package` + rebuild `.skill` |
| Review 2 (BA) | — | — | Không có số liệu tách riêng — BA gửi feedback ngay, không tự báo thời gian riêng cho vòng này | Phát hiện: WTT/WKTT (sau xác nhận là BA gõ nhầm ở review 1, không phải rule sai), `医師以外`→"ngoài 医師", bỏ dấu "—" |
| Sửa vòng 3 (skill) | 15:54:33 | 16:00:34 | 6 phút | Revert WTT code, sửa `医師以外`, bỏ dấu em-dash, cập nhật `vocabulary.json` + `changelog.md` (đính chính) |
| Review 3 (BA) | — | — | Không có số liệu tách riêng | Phát hiện: nguyên tắc hoa/thường tổng quát (user/đối tượng áp dụng giữa câu), "có mặt"→"có check-in log", cột Đơn vị bị bỏ trống |
| Sửa vòng 4 (skill) | 16:22:55 | 16:27:15 | 4 phút | Sửa hoa/thường, thêm rule `co-mat-checkin-log`, điền 13 giá trị Đơn vị, viết lại `sentence_start_capitalization` thành 1 nguyên tắc chung, sửa `checklist.md` |
| **Tổng có số liệu** | | | **10 + 17 + 6 + 4 = 37 phút** | Đây là tổng "BA review lần 1 + skill sửa cả 3 vòng" — KHÔNG bao gồm thời gian review 2 và 3 (BA không tự báo số phút, không suy diễn thêm) |

**Vì sao KHÔNG hạ thấp số 17 phút xuống theo cảm nhận của BA**: khi BA đặt câu hỏi nghi ngờ số này
(2026-08-20, cùng ngày), agent đã kiểm tra lại — 2 mốc `15:30:18`/`15:47:31` là kết quả thật của 2 lệnh
`date`, không phải số tự tính/làm tròn, và khối lượng việc trong khoảng đó (liệt kê ở dòng "Sửa vòng 2"
trên) tương ứng với hàng chục lệnh gọi tool tuần tự. Sửa số theo cảm nhận (không có bằng chứng mới) sẽ
là bịa số — đúng điều mục "Giới hạn thật của bảng này" phía trên file này cảnh báo tránh. Nếu tổ chức
muốn số liệu tin cậy hơn cho việc chấm điểm, cách đúng là **đo độc lập bằng công cụ ngoài phiên chat**
(ví dụ: BA tự bấm giờ ngoài, hoặc dùng timestamp hệ thống của Claude Code/Google Sheets API log) ở
ticket kế tiếp, không phải điều chỉnh số đã ghi theo trí nhớ.
