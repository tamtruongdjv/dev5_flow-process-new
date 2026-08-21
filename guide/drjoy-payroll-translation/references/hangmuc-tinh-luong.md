# Sheet "Hạng mục tính lương" (JP gốc: `給与連携項目一覧...`)

Sheet chi tiết nhất, liệt kê **từng cột dữ liệu** sẽ export ra file lương, dạng 1 dòng = 1 cột export.
**Tên sheet giữ nguyên JP** vì đó chính là tên template sinh trên hệ thống Dr.JOY — không dịch tên sheet.
Một bệnh viện có thể có nhiều sheet loại này, tách theo nhóm đối tượng (ví dụ 1 bệnh viện đã tách riêng
`「医師」`, `「医師以外」`, `「職員有給欠勤遅刻早退」`, `「老健夜勤当直」`).

## Cấu trúc cột (header)

Header lặp lại giữa các file, có thể thiếu/dư vài cột tùy độ phức tạp bệnh viện:

| Header VN | Header JP gốc | Nội dung | Dịch hay giữ JP? |
|---|---|---|---|
| Hạng mục / # | # | Số thứ tự cột | — |
| Tên hạng mục | 項目名 | Tên cột export | **Song ngữ cho MỌI item, không chỉ item mới**: `{JP gốc}\n{VN dịch}` trên 2 dòng — dòng dưới dùng đúng thuật ngữ chuẩn hoá ở `terminology.md` mục 6 (ví dụ `超勤時間125`→"OT 125", `夜勤時間`→"Giờ đêm", `休日勤務135`→"Đi làm ngày nghỉ 135") |
| Code | コード | Mã cột nếu có (thường trống) | Giữ JP nếu có |
| Hạng mục Dr.JOY | Dr.JOYの項目名 | Tên field/cột đã có sẵn trong template hệ thống | **Chỉ JP** (field gốc hệ thống, không phải nội dung dịch) |
| Nội dung export ① | 出力内容① | Mô tả logic tính giá trị export | **Chỉ VN**, diễn giải lại — xem văn phong ở mục dưới |
| Vượt quá 60h | 60時間超えの累計対象 | Cột này có tính vào lũy kế mốc 60h/tháng không: `◯` | Giữ ký hiệu `◯` |
| Nội dung export ② (cột "bổ sung") | 出力内容②(端数処理) | Làm tròn / ghi chú thêm riêng cho hạng mục này | **Chỉ dịch nếu khác Điều kiện chung** — xem quy tắc riêng ở mục dưới |
| Bổ sung | 補足 | Ghi chú thêm cho hạng mục (ví dụ "dùng làm phụ cấp X", ví dụ tính toán cụ thể) | **Header dịch, nội dung cũng dịch sang VN** — không còn giữ JP như bản cũ |
| Giá trị min | 最小値 | Giá trị khi cell rỗng | Giữ `-` nếu nguyên bản `-`; dịch `空欄`→**"Blank"** |
| Tài liệu tham khảo | 参考資料 | Ghi chú/ví dụ tham khảo bổ sung (nếu có nội dung, không chỉ `-`) | Dịch nội dung nếu có, giữ `-` nếu trống |
| Format | 形式 | Kiểu dữ liệu | **Dịch sang VN**: `文字列`→"Chuỗi ký tự", `半角数字`→"Chữ số halfsize", `半角数字　整数`→"Chữ số halfsize (số nguyên)"; giữ nguyên pattern ngày `yyyy/MM/dd` (không dịch pattern) |
| Đơn vị | 単位 | Tag phân loại loại dữ liệu của item | **Header dịch** thành "Đơn vị", nhưng **giá trị bên trong vẫn giữ JP** (1 trong 5 option chuẩn) — xem quy tắc riêng ở mục dưới |
| Option khi chọn trong template | — | Từ khoá/option hiển thị khi chọn template | Header viết đúng **"Option khi chọn trong template"** (không viết "Từ khoá tìm kiếm khi chọn template") |
| e.g. | — | Ví dụ mẫu | Giữ nguyên (ví dụ số/tên, không cần dịch) |
| Export PDF | 帳票出力 | Có xuất trong bản PDF/report không (`◯`) | Giữ ký hiệu |
| Ghi chú | — | Ghi chú thêm khi cột Export PDF = ◯ | Header viết đúng **"Ghi chú"** (không viết "Ghi chú khi có") |
| Estimate | 見積 | Cột nội bộ dev/estimate | Header dịch thành "Estimate". **Dòng legend (dòng 2, giải thích ký hiệu) luôn để TRỐNG, không dịch** — chỉ dịch giá trị từng dòng dữ liệu (item) từ dòng 3 trở xuống: `新規（難）`→"Mới (khó)", `新規（易）`→"Mới (dễ)", `既存（難）`→"Có sẵn (khó)", `既存（易）`→"Có sẵn (dễ)", `既存（無）`→**"Có sẵn"** (không thêm "(không)"), `-`→"-" |
| Dev / Tester | 開発CD・UT(h) / 試験(h) | Số giờ estimate | Dịch header thành "Phát triển"/"Kiểm thử", giá trị là số nên không cần dịch |

## Cột "đơn vị" (単位) — luôn phải có, luôn ép về 5 option chuẩn

Cột `単位` luôn phải có ở mọi bệnh viện, và giá trị luôn được **chuẩn hoá về đúng 1 trong 5 option JP**
dưới đây — **không giữ nguyên giá trị cũ có sẵn trong spec** (giá trị cũ, nếu có, coi là lỗi thời, luôn
thay bằng 1 trong 5 option chuẩn):

| Option JP | Dùng khi hạng mục (dòng) mô tả... |
|---|---|
| 時刻 | Mốc giờ, dạng starttime–endtime (giờ checkin, giờ bắt đầu/kết thúc OT...) |
| 時間 | Số giờ (các cột hệ số OT xx/100, số giờ làm việc, giờ giảm trừ...) |
| 回数 | **CHỈ dùng khi "Nội dung export ①" thực sự mô tả rõ đang tính SỐ LẦN hoặc SỐ NGÀY** (ví dụ "Count theo plan có WTT code...", "Số lần đi muộn ca...") |
| スタッフ情報 | Thông tin của user: tên, employee code, phòng ban, workform, work pattern, jobtype, mã/tên tùy ý gắn với user |
| その他 | **Mặc định cho MỌI trường hợp còn lại** — bao gồm cả khi "Nội dung export ①" là `Export blank`/chưa có nội dung, cột export cố định, cột mã phân loại (区分), tháng năm/ngày (開始日/終了日)... |

**Quy tắc quyết định 回数 vs その他 (chuẩn 2026-08-18, override mọi suy đoán theo TÊN hạng mục)**:
1. Đọc nội dung thật của "Nội dung export ①" (cột G) của đúng dòng đó.
2. Nếu nội dung đó **mô tả rõ công thức đếm số lần/số ngày** (có chữ "Count", "số lần", "số ngày"...) →
   `回数`.
3. Nếu nội dung là **`Export blank` (item chưa có dữ liệu/công thức)**, hoặc bất kỳ nội dung nào KHÔNG
   mô tả rõ đếm số lần/ngày → `その他`.
4. **KHÔNG suy đoán theo tên hạng mục** (ví dụ tên có chữ "回数" hay "実額" không đủ để quyết định) —
   hạng mục tên có "...回数" nhưng nội dung export đang là `Export blank` (chưa xác nhận nghiệp vụ) thì
   vẫn phải là `その他`, đến khi nào nội dung export có công thức đếm cụ thể mới đổi sang `回数`.

- **Nếu sheet đã có cột `単位` với giá trị khác** (ví dụ `年月日`, `日数`, `コード`, `文字列`...): áp quy
  tắc quyết định ở trên theo đúng nội dung "Nội dung export ①" của dòng đó — không giữ giá trị cũ.
- **Nếu sheet chưa có cột `単位`**: tự động thêm 1 cột mới vào vị trí **ngoài cùng bên phải** của bảng,
  format (border, font, độ rộng...) giống các cột còn lại.
- Luôn set **data validation dropdown (ONE_OF_LIST)** đúng 5 giá trị chuẩn trên cột `単位` (dù cột đã có
  sẵn hay mới thêm) — không để dạng text thuần.
- Không để trống, không hỏi lại BA cho từng dòng trừ khi thật sự không đoán được ý nghĩa hạng mục.

## Cột "Nội dung export ①" khi JP gốc ghi 空欄/空白 — dịch NGAY "Export blank", không hỏi lại

Khi giá trị JP gốc của "Nội dung export ①" là `空欄` hoặc `空白` (item chưa có công thức/chưa xác nhận
nghiệp vụ), **dịch ngay là "Export blank"** — vì bản chất spec của các cột này đã là "chưa/không xuất dữ
liệu", không cần xác định thêm nghiệp vụ hay hỏi lại BA. Làm nhanh, không dừng lại suy nghĩ cho từng dòng
loại này — đây là quy tắc máy móc 1-1, khác với "Blank" dùng ở cột `Giá trị min` (giá trị mặc định khi ô
trống, ngữ cảnh khác).

## Cột "bổ sung" (làm tròn / ghi chú thêm) — tránh dịch trùng với Điều kiện chung

Cột `出力内容②(端数処理)` / "Nội dung export ②" / "Phân loại" ở mỗi dòng hạng mục thường chứa nội dung
làm tròn hoặc ghi chú bổ sung riêng cho hạng mục đó. Quy tắc dịch (luôn áp dụng, không phân biệt version
file mẫu cũ/mới):

- **Nếu nội dung giống với nội dung đã mô tả ở sheet `Điều kiện chung`** (thường trùng category #25
  "Làm tròn theo tháng", hoặc category liên quan khác như #10 Giờ khấu trừ, #15 Mốc 60h...) →
  **để trống**, không dịch lại.
- **Chỉ dịch khi nội dung khác** với quy tắc chung (hạng mục này có cách làm tròn riêng, hoặc ghi chú
  đặc biệt không nằm trong Điều kiện chung) — chỉ ghi đúng phần khác biệt.
- **Nếu spec đang dịch không có cột này** (đã bị ẩn, hoặc bản gốc không có) → coi như không có nội dung
  đó, bỏ qua, không cần thêm/hỏi lại.
- Khi có nội dung khác biệt cần dịch và đó là quy tắc làm tròn dạng "Tổng giờ mỗi mục trong 1 tháng:
  làm tròn xuống dưới X giờ", viết theo mẫu câu chuẩn: **"Làm tròn theo tháng: dưới X giờ làm tròn
  xuống"** (không viết "Tổng giờ mỗi mục trong 1 tháng: làm tròn xuống dưới X giờ").

## Cột "Nội dung export ①" cho các item ngày (開始日/終了日) — luôn nêu rõ "staff month"

Với 2 item `開始日`/`終了日` (ngày bắt đầu/kết thúc của đơn vị dữ liệu `staffmonth`), dịch rõ là **"Ngày
bắt đầu staff month"** / **"Ngày kết thúc staff month"** — KHÔNG viết chung là "Ngày đầu tháng"/"Ngày
cuối tháng", vì staffmonth không chắc trùng đúng mốc đầu/cuối tháng theo lịch (dịch chung dễ sai nghĩa).

## Văn phong dịch cột "Nội dung export ①" (quan trọng nhất)

Business logic — không dịch nguyên câu JP mà diễn giải theo bộ thuật ngữ chuẩn hoá của Dr.JOY (xem
`terminology.md`). Khuôn mẫu câu lặp lại nhiều:

- `"Export là {số}"` — giá trị cố định, không phụ thuộc dữ liệu thực tế.
- `"Số giờ actual trong plan inside ..."` / `"Giờ OT ban ngày/ban đêm trong/ngoài sở định vào ngày
  {daytype}"` — công thức chuẩn cho các cột hệ số OT (xx/100).
- `"Số lần set plan {inside/outside} với WTT code là {mã}"` — công thức chuẩn cho cột đếm số lần phụ
  cấp theo WTT code.
- `"Số ngày set plan có WTT code = {mã} và có checking log full plan đó"` — công thức đếm số ngày trực
  (当直/夜勤/待機...), kèm ghi chú xử lý plan xuyên ngày.
- Luôn thêm dòng `※` bắt đầu để ghi chú case đặc biệt/ngoại lệ — giữ format `※` giống JP gốc, không đổi
  sang bullet khác.
- Khi có VÍ DỤ minh hoạ số cụ thể, giữ format `VD: {input} → {output}` (ví dụ `VD: 20:29→20,
  20:30→21`), không diễn giải lại bằng câu văn.

### Cho các item hệ số OT (xx/100) — viết GỘP thành 1 câu, KHÔNG nhắc lại mã, KHÔNG cross-ref (chuẩn từ 2026-08-18)

Với các item `超勤時間125/135/150/160/175/185`, `休日勤務135`, `休日深夜160`, `夜勤時間`... viết
**1 câu duy nhất** gộp cả điều kiện daytype + điều kiện ngày lễ (nếu có) + điều kiện mốc 60h, theo mẫu:

> "Giờ OT ban {ngày/đêm} vào ngày có daytype là {daytype...}, đồng thời không phải ngày lễ khi chưa
> vượt quá mốc 60h" / "...sau khi vượt quá mốc 60h" / "...hoặc ngày lễ có daytype là {daytype...}"

- **KHÔNG lặp lại mã hệ số** (`125/100`...) trong câu — mã đã có sẵn ở cột "Tên hạng mục" (dòng JP) và
  cột ghi chú riêng, lặp lại là dư thừa.
- **KHÔNG cross-reference** sang sheet `Điều kiện chung` (không viết `※Chi tiết xem Điều kiện chung
  #15`, `※Chi tiết hệ số xem Bảng pattern`) — viết đủ điều kiện ngay trong câu này, người đọc không cần
  nhảy sang sheet khác.
- Đây là style khác với template `Số giờ actual trong plan inside...`/`Số lần set plan...` ở trên (vẫn
  dùng cho item không phải hệ số OT như `職員番号`, `氏名`...) — 2 style tồn tại song song theo đúng loại
  item, không thay thế nhau.

## Sheet "Bảng pattern" (JP gốc: `割増パターン表`)

Bảng tra cứu 2 chiều — trục ngang là `Work pattern × Workform`, trục dọc là `Daytype × loại giờ (actual
trong plan inside / OT) × Ban ngày/Ban đêm`, ô giao nhau là mã hệ số OT áp dụng (`100/100`, `125/100`,
... hoặc `ー` nếu không áp dụng). Không dịch mã hệ số, chỉ dịch nhãn hàng/cột và câu chú thích định
nghĩa ngày lễ (đã liệt kê ở `zentai-jouken.md` category #23).

## Kiểm tra chữ gạch ngang (strikethrough) trước khi dịch — BẮT BUỘC

Đọc bằng `get_sheet_values` (hoặc `get_sheet_table`) **chỉ trả về text thô, không thấy được format**
như gạch ngang (strikethrough), tô màu, in đậm... Nội dung bị gạch ngang trong spec JP gốc là nội dung
**đã bị huỷ/không còn hiệu lực** (ví dụ 1 điều kiện tính toán cũ đã bị thay bằng điều kiện khác, hoặc 1
hạng mục không còn áp dụng cho work pattern/workform đó) — **không dịch theo nội dung bị gạch ngang**.

Quy trình bắt buộc trước khi dịch nội dung 1 sheet:
1. Gọi `get_cell_formats` cho vùng dữ liệu (ví dụ `F3:S32`) để lấy `strikethrough: true/false` từng cell.
2. Với cell có `strikethrough: true`: coi nội dung đó là **không hợp lệ** — không dịch theo nội dung
   này. Xử lý như hạng mục "không áp dụng" (dịch tương đương "Blank"/để trống), trừ khi sheet khác cùng
   nhóm cho thấy rõ nội dung thay thế hợp lệ (không bị gạch) — khi đó dùng nội dung thay thế đó.
3. Nếu không chắc nội dung nào đúng khi có gạch ngang, hỏi lại BA trước khi dịch, không tự đoán.

`get_cell_formats` trả kết quả rất lớn (dễ vượt giới hạn token) — nên gọi theo từng sheet riêng, hoặc
dùng Agent con để đọc + lọc `strikethrough: true` rồi trả lại danh sách cell bị ảnh hưởng.

## Nội dung export ① dài, có nhiều phần rõ ràng (ví dụ tách theo Workform) — chia đoạn + bold tiêu đề phụ

Khi 1 item có nội dung export dài và tách rõ theo nhiều điều kiện (ví dụ khác nhau giữa Workform
Fulltime và Workform khác Fulltime), trình bày lại theo cấu trúc:

```
{Câu mô tả chung, giữ nguyên}

**Workform Fulltime**
{Mô tả riêng cho Fulltime}

**Workform khác Fulltime**
{Mô tả riêng cho case còn lại}
```

Tiêu đề phụ (`Workform Fulltime`, `Workform khác Fulltime`...) phải **bold thật trong cell** (không phải
chỉ viết hoa/gạch đầu dòng) — MCP tool `format_cells` KHÔNG làm được việc này (chỉ format nguyên cell,
không bold được 1 đoạn trong khi phần còn lại của CÙNG cell vẫn chữ thường). Phải dùng
**`scripts/apply_rich_text.py`** — gọi trực tiếp Google Sheets API với `textFormatRuns` (kỹ thuật giống
skill `drjoy-ticket-requirements` dùng ở `sync_req_to_sheet.py`), KHÔNG dùng MCP `update_sheet_values`
cho các cell cần bold từng phần.

Cách dùng: viết nội dung với cú pháp `**text**` để đánh dấu đoạn cần bold, rồi gọi:
```bash
python scripts/apply_rich_text.py <spreadsheet_id> --batch-file items.json
# items.json: [{"range": "SheetName!G10", "text": "Câu chung.\n\n**Workform Fulltime**\n..."}]
```
Có thể gộp nhiều cell vào 1 file `items.json` để chỉ tốn 1 lần gọi API (`batchUpdate`) — ưu tiên cách
này khi cần bold nhiều item trong 1 lần chạy. Script tự tìm `credentials.json`/`token-sheets.json` dùng
chung với `drjoy-ticket-requirements` ở gốc repo — không cần đăng nhập lại nếu đã auth trước đó.

**Chỉ áp dụng khi nội dung thật sự có nhiều phần rõ ràng** (ví dụ khác biệt theo Workform/daytype) — item
mô tả ngắn, 1 câu duy nhất thì KHÔNG cần chia đoạn/bold, giữ nguyên viết liền theo văn phong chuẩn ở mục
trên.

## Ghi nhiều item liên tiếp (sheet >50 item) — luôn verify lại số dòng bằng cột `#`

Khi ghi nhiều batch `update_sheet_values` liên tiếp cho sheet có nhiều chục/trăm item (ví dụ 1 ticket
thật đã gặp 143 item), rất dễ **lệch dòng 1-2 dòng** nếu 1 batch có ít/nhiều dòng hơn dự tính (ví dụ
để sót 1 dòng trống ngăn cách nhóm item, hoặc đếm nhầm độ dài mảng) — lỗi này không báo lỗi API, chỉ lặng
lẽ ghi sai dòng, rồi lỗi cộng dồn cho mọi batch ghi SAU đó (kể cả cột khác như `単位`).

**Sau khi ghi xong toàn bộ item, luôn fetch lại toàn bộ cột `#` (ví dụ `B3:B150`) để xác nhận số thứ tự
đúng theo hàng dọc, không suy đoán vị trí dòng từ công thức tự tính** (`row = item + N`) — công thức này
dễ sai ngay khi có 1 dòng trống xen giữa (JP gốc thường chèn dòng trống phân nhóm). Nếu phát hiện lệch,
sửa lại theo đúng số ở cột `#` thực tế, không sửa theo công thức đã tính trước.

## Việc còn mở (chưa có quy tắc chuẩn, cân nhắc hỏi BA nếu gặp)

- Danh sách đầy đủ mã hệ số OT (`xx/100`) và WTT code chuẩn toàn hệ thống (không phụ thuộc bệnh viện) —
  hiện chỉ có bảng tổng hợp sơ bộ ở `terminology.md` mục 4, đúc kết từ 5 file mẫu.
- Quy tắc quyết định khi nào tách nhiều sheet `Hạng mục tính lương` cho 1 bệnh viện (theo jobtype,
  workform, nhóm phụ cấp...) — hiện chỉ thấy qua 1 case thực tế (tách theo 4 nhóm), chưa có quy tắc rõ.
