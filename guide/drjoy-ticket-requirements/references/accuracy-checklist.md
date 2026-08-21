# Accuracy Checklist — Fact vs Decision

> **Bắt buộc chạy sau bước ⑦ Draft, trước bước Decision audit (Mode A workflow SKILL.md).**
> Mục tiêu: loại lỗi *"đọc nhầm nhánh code, dừng điều tra quá sớm, thiếu từ điển, dữ kiện nội bộ lẫn vào REQ"* — không phải Q&A thiếu, mà là **thông tin sai/thiếu do quy trình điều tra hoặc soát cẩu thả**, phát hiện thật ở #272614 (2026-08-07).

---

## 1. Ca thật đã xảy ra — vì sao sai

| # | Sai | Nguyên nhân gốc | Đáng lẽ phải làm |
| - | --- | ---------------- | ----------------- |
| 1 | Format tên file lấy từ nhánh `isWorkReportExcel` (Work Report/PDF), gán luôn cho Dayoff Report | Tìm thấy code path "trông giống" liên quan đến từ khóa đang tìm → dừng lại, không kiểm tra còn nhánh **khác** cho đúng đối tượng ticket không | Grep theo đúng report-type constant / màn hình trong scope; nếu có ≥2 nhánh giống nhau, đọc **hết** rồi mới chọn nhánh khớp |
| 2 | Ghi "{識別名} chưa xác định được là tên user hay phòng ban" | Trace `getDisplayName()` được nửa chừng rồi dùng câu hỏi mở làm lối thoát, trong khi đây là field cụ thể — **truy được** | `displayName` gắn với entity nào → luôn truy đến hàm set/get gốc (ở đây là `getDisplayNameByReportType`) trước khi kết luận "chưa xác định" |
| 3 | Dùng "nhãn" 5 lần dù `terminology.md` đã có sẵn `nhãn → text label` **từ trước** ticket này | Chỉ tra từ điển cho các từ "nhìn rõ là JP" lúc bắt đầu viết; không soát lại toàn bộ Description sau khi viết xong | Terminology self-audit là bước **riêng, sau khi draft xong** — không lồng vào lúc đang gõ |
| 4 | "Danh sách loại report được phép chọn phải mở rộng đồng thời ở cả phía màn hình và phía xử lý tạo file" — BA đọc hiểu nhầm sang AT0029 | Đưa nguyên chi tiết đồng bộ code nội bộ (FE/BE whitelist) vào Description khách đọc — vi phạm NEVER "jargon kỹ thuật" đã có sẵn, nhưng không tự áp khi viết | Mỗi bullet Update phải qua §5 bên dưới trước khi viết vào Description |
| 5 | Liệt kê `表示件数`, chi tiết escaping `/` → `_`, nhắc "bản Excel" lặp lại dù không cần | Chép nguyên mọi thứ tìm được lúc điều tra vào Description, không lọc theo "có phục vụ quyết định nào không" | Mỗi bullet Hiện tại phải trả lời được: nó làm nền cho bullet Update / Q&A nào? Không có → cắt |
| 6 | Hiện tại: 2 ý đầu nói Dayoff, ý 3 nhảy sang Work Report, ý 4 quay lại Dayoff | Viết bullet theo **thứ tự tìm ra lúc điều tra** (Phase A → Phase B → code), không viết lại theo thứ tự người đọc cần | Sau khi có đủ finding, nhóm lại theo chủ đề rồi mới viết — xem §6 |

---

## 2. Fact vs Decision — phân loại trước khi viết bất kỳ câu "chưa rõ" nào

| Loại | Định nghĩa | Xử lý |
| ---- | ---------- | ----- |
| **Fact** | Có câu trả lời khách quan, tồn tại sẵn trong code/spec — chỉ là mình chưa đọc tới | **Bắt buộc trace tới cùng.** Không được viết "chưa xác định" nếu chưa thử hết cách grep hợp lý |
| **Fact không verify được** | Logic nằm ngoài phạm vi truy cập (service khác, repo chưa clone, DB) | Ghi rõ **tên service/lý do cụ thể** — "nằm ở service X, ngoài repo đã clone" — không viết mơ hồ "chưa xác định" |
| **Decision** | Không có đáp án đúng/sai — phụ thuộc lựa chọn nghiệp vụ của BA/JP | Đưa vào Q&A, **không** để trong Description như một câu hỏi mở nửa vời |

**Phép thử nhanh:** nếu câu hỏi là *"code đang làm gì?"* → Fact, phải trace. Nếu là *"nên làm gì?"* → Decision, đưa Q&A.

### Same-subject verification (khi Phase B tìm thấy code path)

Khi ticket nói về màn hình/tính năng **X** (vd. Dayoff Report), và code investigation trả về một nhánh xử lý **trông giống** nhưng thực chất phục vụ **Y** (vd. Work Report):

```text
① Đừng dùng nhánh Y ngay. Grep lại bằng đúng report-type constant / screen ID của X.
② Nếu tìm thấy nhánh riêng cho X → đọc nhánh đó, nhánh Y chỉ dùng để đối chiếu (tham khảo).
③ Nếu 2 nhánh cùng field nhưng khác biến (vd. getYear() vs request.getYear()) →
   PHẢI nêu rõ khác nhau ở đâu, không giả định chúng giống nhau.
④ Không tìm thấy nhánh riêng cho X → nói rõ "dùng chung logic với Y" là một FACT đã verify,
   không phải giả định.
```

---

## 3. Terminology self-audit — bước riêng, chạy SAU khi draft xong

Không tra từ điển "khi đang viết" — làm vậy chỉ bắt được từ "nhìn rõ là lạ". Làm đúng thứ tự:

```text
① Viết xong Description (Hiện tại + Update)
② Đọc lại TỪNG bullet — với mỗi cụm VN không phải tên riêng / số liệu:
   hỏi "cụm này đã có trong terminology.md chưa, dù chỉ gần giống?"
③ Chạy validate_requirements.py — đây là lưới an toàn thứ 2, không phải thứ 1
④ ERROR/WARNING xuất hiện → sửa tại nguồn (Description), không sửa để "qua được validator"
```

`forbidden-terms.json` bắt được phần lớn nhưng **không phải tất cả** — không có quy tắc nào bắt được lỗi ngữ nghĩa kiểu "đọc nhầm nhánh code" ở mục 1. Validator là lưới cuối, không thay được bước đọc lại bằng mắt.

---

## 4. Nguồn phải đọc trước khi viết Description có liên quan code

| Tình huống | Nguồn bắt buộc đọc trước |
| ---------- | ------------------------ |
| Mô tả format / hành vi hiện tại của MỘT màn hình cụ thể | Đọc method xử lý **đúng** report-type/screen đó — không suy từ method của màn hình khác dù giống tên |
| Có ≥2 report type / flow tương tự trong cùng file | Đọc **cả hai** nhánh, so sánh khác biệt, không chọn nhánh đọc trước làm đại diện |
| Field lấy từ object không rõ nguồn (`request.getX()`) | Trace ngược tới nơi field được set — tên hàm builder, hoặc định nghĩa enum/constant liên quan |
| Logic nằm ở service không có trong repo đã clone | Nói thẳng trong `qa-proposed.md`: **"không verify được — logic nằm ở {tên service}"** — không im lặng bỏ qua, không đoán |

---

## 5. REQ Description content filter — mỗi bullet phải qua

Trước khi một bullet được viết vào Description (Hiện tại hoặc Update), tự hỏi theo thứ tự:

```text
① Có ảnh hưởng quan sát được tới UI / hành vi mà User, Dev, Test cần biết không?
   KHÔNG → cắt (hoặc chuyển qa-proposed.md nếu cần trace nội bộ)

② Đây có phải chi tiết đồng bộ / kỹ thuật nội bộ giữa các tầng code
   (vd. "FE và BE phải cùng mở rộng", cache, escaping, gRPC, whitelist)?
   CÓ → cắt khỏi Description, Dev tự biết khi implement — ghi ở decision audit thay vì bullet Update

③ Đây có phải tiêu chí nghiệm thu (検収条件) đã có sẵn nguyên văn trong ticket gốc?
   CÓ → không lặp lại trong Description; Test lấy trực tiếp từ ticket

④ Bullet này có phục vụ trực tiếp một bullet Update khác hoặc một Q&A cụ thể không?
   KHÔNG → cắt (đặc biệt áp dụng cho bullet Hiện tại — nó chỉ tồn tại để làm nền cho Update)

⑤ Bullet này có **lặp** ý đã nêu ở bullet/option khác không? (vd. text label option đã có trong `2 option:`)
   CÓ → cắt — đặc biệt sau Mode B, không copy nguyên câu trả lời Q&A nếu đã tổng hợp ở chỗ khác (#272614 BA review 2026-08-21)

⑥ Một bullet có quá nhiều câu / chi tiết format (tên file, tên sheet) không?
   CÓ → tách sub-bullet; format: `Tên file = [pattern…]` / `Tên sheet = [pattern…]` (chỉ pattern trong ngoặc vuông) — xem writing-rules §Viết ngắn gọn

⑦ Bullet này mô tả HÀNH VI/SPEC, hay đang ghi chú NỖ LỰC/QUY TRÌNH triển khai
   (vd. "không cần sửa code", "hạng mục này để Test xác nhận")?
   LÀ GHI CHÚ NỖ LỰC → cắt khỏi Description, chuyển sang cột 備考 (Notes) —
   Dev/TE đọc Update bullet sẽ tự suy ra được có cần sửa code hay không,
   không cần một bullet riêng NÓI RẰNG không cần sửa (#272614 BA review 2026-08-07)
```

Qua hết 5 câu mà vẫn giữ được → mới viết vào Description.

---

## 6. Structuring pass — viết theo thứ tự người đọc, không theo thứ tự điều tra

Sau khi Phase A/B/C xong và đã lọc bullet theo §5, **nhóm lại trước khi viết**:

```text
Hiện tại:
  ① Fact về MÀN HÌNH / TÍNH NĂNG ticket đang sửa — luôn đứng đầu
  ② Fact hỗ trợ trực tiếp cho Q&A — nếu fact rẽ nhánh theo điều kiện
     (có/không lịch sử, có/không group…) và đúng nhánh đó ticket đang xử lý,
     viết thành case (a)/(b) tường minh, không để 2 fact rời rạc rồi
     mong người đọc tự nối chúng với Update (chốt BA 2026-08-14)
  ③ Tham chiếu màn hình/option KHÁC đã Release — luôn cuối cùng,
     đánh dấu rõ (Tham khảo — đã Release, ticket này không sửa)

Update:
  ① Thay đổi UI chính
  ② Danh sách option + ý nghĩa (nếu có) — mọi bullet chỉ áp dụng riêng
     cho 1 option cụ thể (tên file/sheet, cách chia, cap số lượng, label…)
     phải lùi làm con của option đó, không để ngang hàng (chốt BA 2026-08-14)
  ③ Từng điểm chờ chốt Q&A — theo đúng thứ tự ưu tiên Q1, Q2, …; trong mỗi
     nhóm option, tổng quan (tên file/sheet là gì) trước, chi tiết logic sau
  ④ Hành vi phụ thuộc / edge case
  ⑤ Bullet bắt buộc cuối: "Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện"
     — nếu ticket có nhiều loại report/feature cùng nhóm, nêu thêm
     "đối ứng cho tất cả các loại {report/feature} đang có trên màn hình"
     kèm liệt kê cụ thể (chốt BA 2026-08-14, xem writing-rules.md)
```

Không viết bullet theo thứ tự "tìm ra lúc nào thì ghi lúc đó" — điều tra và trình bày là hai bước khác nhau.

---

## 7. Final self-check gate — trước khi chạy `validate_requirements.py` lần cuối

Đọc lại toàn bộ Description một lượt như một BA lần đầu thấy tài liệu, tự hỏi:

```text
[ ] Mọi "chờ chốt Q&A" — có thật sự là Decision (§2), không phải Fact tôi chưa trace hết?
[ ] Mọi thuật ngữ — đã soát lại theo §3 (bước riêng, không phải lúc đang viết)?
[ ] Mọi bullet — đã qua bộ lọc §5 chưa, hay tôi giữ lại vì "tìm được thì tiếc"?
[ ] Thứ tự bullet — đúng §6 (chủ thể ticket trước, tham chiếu sau) chưa?
[ ] Có claim nào tôi *đoán* nhưng viết như thể đã verify không? Nếu có → quay lại trace hoặc gỡ bỏ
[ ] Mỗi câu Q&A — đã chọn đúng kiểu (1)/(2)/(3) chưa (writing-rules §Q&A DO), hay tôi đang
    hỏi mở kiểu (3) / liệt kê nhiều lựa chọn ngang nhau (2) trong khi đáng lẽ có 1 phương án
    rõ ràng hợp lý hơn nên đề xuất thẳng theo kiểu (1)?
[ ] Đọc lại Hiện tại — có bullet fact nào rẽ nhánh theo điều kiện mà chưa nối rõ với Update
    bằng case (a)/(b) không (BA review 2026-08-14)?
[ ] Bullet nào chỉ áp dụng cho 1 option cụ thể trong "N option:" — đã lùi làm con của option
    đó chưa, hay đang để ngang hàng?
[ ] "Phạm vi thay đổi" — ticket có nhiều loại report/feature cùng nhóm thì đã nêu đủ 2 chiều
    (bệnh viện + loại report/feature, liệt kê cụ thể) chưa?
```

Chỉ báo xong khi cả 6 mục trên đều Pass.
