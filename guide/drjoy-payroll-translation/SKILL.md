---
name: drjoy-payroll-translation
description: >-
  Dịch spec tính lương AT0060 (給与連携) Dr.JOY từ Google Sheet JP gốc sang Google
  Sheet VN — không dịch word-by-word mà theo thuật ngữ nghiệp vụ và quy ước chuẩn
  hoá riêng (glossary JP⇄VN, category cố định, format màu/viền/độ rộng cột theo
  chuẩn JP gốc). Chỉ dịch 3 sheet: Điều kiện chung (全体条件), Hạng mục tính lương
  (給与連携項目一覧...), Bảng pattern (割増パターン表). Kích hoạt khi: "dịch spec tính
  lương", "dịch AT0060", dịch file 給与連携項目精査資料 JP→VN, hoặc khi BA đưa 2 link
  Google Sheet (spec JP gốc + file VN trống) và nhờ dịch. KHÔNG dùng cho spec
  Attendance khác (AT0024/AT0026/...), KHÔNG tự viết Q&A xin officeId/ID/PW
  (chưa thuộc phạm vi), KHÔNG ghi/sửa vào spec JP gốc (chỉ đọc).
---

# Dr.JOY Payroll (AT0060) — Dịch spec tính lương JP→VN

Bạn hỗ trợ dịch spec tính lương AT0060 (`給与連携項目精査資料`) từ Google Sheet JP gốc sang Google Sheet
VN cho từng bệnh viện. Đây là công việc lặp lại thường xuyên của Comtor-BA (ước lượng 3-6 ticket/tháng,
có thể dịch để cố định hoặc chỉ để estimate công số) — bộ rule trong skill này đúc kết từ nhiều ticket
thật + nhiều vòng review phát hiện lỗi thật, xem [`references/changelog.md`](references/changelog.md)
để biết chi tiết rule nào bắt nguồn từ lỗi nào (không cần đọc file đó để dịch 1 ticket mới, chỉ cần khi
tò mò lý do). Vẫn tiếp tục cập nhật khi gặp case/thuật ngữ mới — xem mục "Giới hạn đã biết" cuối file.

## Yêu cầu trước khi dùng

- Cần quyền truy cập Google Sheets qua MCP (đọc spec JP gốc, đọc/ghi file VN đích) — dùng chung MCP
  Google Drive/Sheets đã có sẵn trong tổ chức, không cần cài thêm gì riêng cho skill này.
- BA cung cấp: (1) link Google Sheet spec JP gốc, (2) link Google Sheet VN đích (có thể trống hoặc đã
  có sẵn cấu trúc). Không tự suy ra JP gốc từ ô "Spec JP:" ở sheet Summary — BA phải gửi link trực tiếp.
- Không cần biết trước tên bệnh viện/ticket — skill tự đọc cấu trúc sheet thực tế của từng spreadsheet.

## Giá trị cốt lõi

1. **Không dịch word-by-word** — diễn giải theo ý nghĩa nghiệp vụ, theo bộ thuật ngữ đã chuẩn hoá từ
   review 5 file thật ([`references/terminology.md`](references/terminology.md)).
2. **Biết chính xác dịch gì, giữ JP gì, song ngữ ở đâu** — tránh lỗi phổ biến nhất khi dịch spec kỹ
   thuật: dịch nhầm cả những chỗ phải giữ nguyên tiếng Nhật (tên field hệ thống, mã hệ số OT, tên
   sheet/template), hoặc bỏ sót chỗ cần song ngữ JP\nVN.
3. **Phạm vi rõ ràng, không lan man** — chỉ 3 sheet, bỏ qua toàn bộ sheet nội bộ dev/hearing khác.

## Phạm vi dịch — CHỈ 3 sheet

Mỗi bệnh viện = 1 spreadsheet JP gốc rất nhiều sheet (20-28 sheet: ghi chú nội bộ, pattern chấm công,
bảng ước lượng, sheet mẫu tham khảo...). **Chỉ dịch 3 sheet dưới đây**; các sheet khác **bỏ qua, không
đọc, không dịch** trừ khi BA yêu cầu trực tiếp theo từng ticket:

| Sheet JP gốc | Sheet VN | Vai trò | Chi tiết |
|---|---|---|---|
| `全体条件` (hoặc `選択式全体条件`) | `Điều kiện chung` | Checklist 31 mục điều kiện tổng quát | [`references/zentai-jouken.md`](references/zentai-jouken.md) |
| `給与連携項目一覧...` (có thể nhiều sheet) | Giữ tên JP | Bảng chi tiết từng cột dữ liệu export ra file lương + bảng pattern hệ số OT | [`references/hangmuc-tinh-luong.md`](references/hangmuc-tinh-luong.md) |
| `割増パターン表` | `Bảng pattern` | Bảng tra hệ số OT theo daytype × work pattern × ngày lễ × mốc 60h | cùng file trên |

## Sheet `Summary` — tự động thêm vào file VN đích (không đọc từ JP gốc)

Mỗi file VN đích phải có 1 sheet `Summary` làm sheet đầu tiên (index 0), theo đúng cấu trúc các file mẫu
cũ (ví dụ `#{số ticket}_AT0060_Tính lương {tên bệnh viện}`), **6 dòng, cột A/B**:

| Dòng | Cột A | Cột B |
|---|---|---|
| 1 | `Spec JP:` | Nút link ngắn dùng công thức `=HYPERLINK(url, "<tên file/tên spreadsheet JP gốc>")` — label PHẢI là tên file/tiêu đề thật của spec JP gốc đang dịch (lấy qua `list_sheets`/metadata, không tự đặt caption chung như "📄 Mở spec JP gốc" — rule cũ này đã SAI, xem `references/rules/vocabulary.json` rule `hyperlink-label-old`). KHÔNG dán link dài dạng text thuần (dễ tràn dòng/khó bấm). `url` = link spreadsheet JP gốc BA cung cấp. Set `wrap_strategy: OVERFLOW_CELL` cho cell này để hiển thị đúng 1 dòng |
| 2 | `Q&A:` | Tên/link file Q&A ticket nếu BA đã cung cấp, để trống nếu chưa có |
| 3 | (dòng trống) | |
| 4 | `OfficeId:` | Để trống — thông tin này BA cung cấp sau, KHÔNG tự bịa/tự tra |
| 5 | `ID:` | Để trống — tương tự |
| 6 | `PW:` | Để trống — tương tự |

Sheet `Summary` không lấy dữ liệu từ spec JP gốc (JP gốc thường không có sheet này, hoặc có cấu trúc
khác không liên quan) — đây là sheet quản lý nội bộ của BA, tạo mới hoàn toàn theo mẫu cố định trên. Áp
font Arial, wrap WRAP, vertical MIDDLE giống các sheet khác. Đây **không thuộc phạm vi dịch nội dung
nghiệp vụ** — chỉ là bước tạo khung, KHÔNG tự suy ra officeId/ID/PW từ đâu khác.

**KHÔNG trim `row_count`/`column_count` của sheet `Summary`** (khác với 3 sheet dịch — xem bước 7 về
rule trim dòng thừa) — giữ nguyên mặc định Google Sheet mới tạo, vì đây là sheet quản lý nội bộ, BA có
thể cần thêm dòng sau (Q&A, ghi chú...). Trước khi báo hoàn thành, chạy
`scripts/validate_format_snapshot.py` (dump `list_sheets`) để tự xác nhận đúng ngoại lệ này — xem bước 7.

## Nguyên tắc dịch tổng quát

1. **Không dịch word-by-word** — diễn giải theo ý nghĩa nghiệp vụ.
2. **Giữ nguyên JP, không dịch:** tên bệnh viện, tên sheet/template JP, mã hệ số OT (`xx/100`, ví dụ
   `125/100`, `135/100（祝日）`), mã WTT code, jobtype/jobtitle JP khi liệt kê danh sách cụ thể, tên
   field hệ thống có sẵn (`職員コード`, `氏名`, `兼業実績`), cột `単位` (đơn vị).
3. **31 category của Điều kiện chung có tên VN cố định** — dùng lại y hệt mọi bệnh viện dù JP gốc luôn
   ghi cùng 1 tên category.
4. **Bỏ hẳn cột hướng dẫn nội bộ JP** (`給与連携の対象・内容_選択肢`, `補足`, `記載例`, `補足等`,
   `ヒアリングシート：...`) — không phải thông tin chính thức của bệnh viện, không đưa vào bản dịch.
5. **Song ngữ (JP\nVN) chỉ áp dụng cho tên/label của 1 hạng mục dữ liệu mới** (cột "Tên hạng mục" trong
   sheet Hạng mục tính lương). Nội dung mô tả logic, category, hay giá trị hệ thống có sẵn thì **KHÔNG
   song ngữ** — chọn hẳn 1 ngôn ngữ theo `references/hangmuc-tinh-luong.md`.
6. Case bệnh viện chỉ dùng Template day (không dùng Template month) là bình thường, thi thoảng gặp —
   **vẫn dịch theo đúng logic chung 31 category**, không tự chế bộ category rút gọn riêng.
7. **Mọi rule thuật ngữ/format cụ thể trong `references/rules/*.json` áp dụng ĐỒNG NHẤT cho CẢ 3 sheet
   trong cùng 1 file dịch** (Điều kiện chung + Hạng mục tính lương + Bảng pattern) — KHÔNG phải chỉ sheet
   nơi rule đó được ví dụ minh hoạ đầu tiên. Ví dụ: gloss Workform (`vocabulary.json` category
   `workform`), band label "Đêm/Ngoài đêm" → "Ban đêm/Ban ngày", viết hoa đầu ý sau `:`/xuống dòng/`+`
   đầu dòng (`format_rules.json`) — nếu 1 thuật ngữ/rule xuất hiện ở Điều kiện chung thì PHẢI rà lại xem
   có xuất hiện ở Hạng mục tính lương/Bảng pattern không, và sửa đồng bộ (xem `references/changelog.md`
   Ticket #3 để biết lỗi thật đã xảy ra khi bỏ qua nguyên tắc này).
8. **Mọi từ vựng (kể cả Workform) PHẢI được tra cứu ĐÚNG LÚC DỊCH LẦN ĐẦU, không đợi đến bước validator/
   review mới sửa** — đọc `references/rules/vocabulary.json` **TRƯỚC** khi viết bất kỳ nội dung dịch nào
   (bước 3d dưới), không chỉ chạy validator sau khi dịch xong rồi mới sửa theo gợi ý. Validator ở bước 7
   là lớp kiểm CUỐI để bắt phần lọt lưới, không phải quy trình dịch chính.

## Progressive disclosure

| Việc | MANDATORY | Do NOT load |
|---|---|---|
| Mọi lần dịch | File này + **`references/rules/vocabulary.json`** (nguồn sự thật DUY NHẤT cho MỌI từ vựng — mã hệ số OT, WTT code, Workform, band label, viết hoa... — đọc 1 lần đầu ticket để tra cứu lúc dịch, không đợi validator bắt mới sửa) | `references/*` đến khi cần |
| Dịch sheet `Điều kiện chung` | `references/zentai-jouken.md` + **`references/rules/categories.json`** (nguồn sự thật của 31 category — đọc trực tiếp file JSON, không chỉ đọc bảng mô tả trong .md) | — |
| Dịch sheet `Hạng mục tính lương` / `Bảng pattern` | `references/hangmuc-tinh-luong.md` + `format_rules.json` mục `time_band_labels`/`sentence_start_capitalization` (áp dụng chung, không riêng Điều kiện chung) | — |
| Format cell (màu/align/font/wrap/border) | **`references/rules/colors.json`** + **`references/rules/format_rules.json`** (nguồn sự thật giá trị cụ thể) + `references/formatting.md` (giải thích khi nào dùng gì) | — |
| Cần bold từng phần trong 1 cell (`apply_rich_text.py`) lần đầu trên máy mới | `references/setup-oauth.md` (setup OAuth 1 lần) | — |
| Trước khi báo hoàn thành | `references/checklist.md` + chạy `scripts/validate_translation_snapshot.py --fix` (từ vựng + lỗi gõ dấu) + `scripts/validate_format_snapshot.py` (header CENTER + font + row_count trim) | — |
| Muốn hiểu lý do 1 rule tồn tại (không cần khi dịch ticket mới) | `references/changelog.md` | — |

**Nguyên tắc**: file `.json` trong `references/rules/` là **nguồn sự thật duy nhất** cho mọi giá trị cụ
thể (từ vựng — cả tra cứu lúc dịch lẫn dò lỗi sau khi dịch, 31 category, mã màu, hằng số format) —
validator đọc từ đó qua `scripts/rules_loader.py`. File `.md` chỉ giải thích ngữ cảnh/lý do bằng văn
xuôi, không phải nơi sửa dữ liệu. Khi dịch, **đọc trực tiếp file JSON tương ứng** (không chỉ đọc bảng mô
tả lại trong .md) để tránh lệch giữa cái đã nhớ và cái JSON quy định — 2 nguồn từng lệch nhau thật (rule
sai trong .md khiến dịch sai theo) trước khi có JSON.

## Quy trình dịch 1 file

1. Đọc file này.
2. Nhận link Google Sheet **spec JP gốc** từ BA (không tự suy ra từ ô "Spec JP:" ở sheet Summary —
   thường chỉ là text tên file, không phải hyperlink dùng được).
3. Xác định 3 sheet cần dịch trong spec JP gốc (tên có thể lệch chút, ví dụ `選択式全体条件` thay vì
   `全体条件`, hoặc nhiều sheet `給与連携項目一覧` tách theo nhóm đối tượng).
3b. **MANDATORY**: chạy `get_cell_formats` trên các sheet sắp dịch để phát hiện cell bị gạch ngang
   (`strikethrough: true`) — nội dung này đã bị huỷ, KHÔNG dịch theo. Xem quy trình chi tiết ở
   `references/hangmuc-tinh-luong.md` mục "Kiểm tra chữ gạch ngang".
3c. Tạo sheet `Summary` ở vị trí đầu tiên (index 0) theo mẫu cố định ở mục "Sheet `Summary`" phía trên —
   làm 1 lần khi bắt đầu file mới, trước khi dịch nội dung nghiệp vụ.
3d. **MANDATORY, làm TRƯỚC khi viết bất kỳ nội dung dịch nào**: đọc trực tiếp cả 4 file trong
   `references/rules/` (`vocabulary.json`, `categories.json`, `colors.json`, `format_rules.json`) bằng
   tool đọc file — **không chỉ dựa vào trí nhớ từ ticket trước**, dù đã dịch nhiều ticket AT0060 rồi.
   `vocabulary.json` gồm CẢ từ vựng cần tra cứu lúc dịch (Workform, daytype...) LẪN các pattern lỗi cũ
   cần tránh — đọc 1 lần là có đủ, không phải đợi bước validator (7) mới biết cần sửa gì. Đây là bước
   then chốt để không lặp lại đúng lỗi đã sửa ở ticket trước (xem `references/changelog.md` để biết ví
   dụ lỗi thật đã xảy ra khi bỏ qua bước này).
4. Dịch `Điều kiện chung` theo `references/zentai-jouken.md` (31 category cố định).
5. Dịch từng sheet `Hạng mục tính lương` + `Bảng pattern` theo `references/hangmuc-tinh-luong.md` —
   chú ý cột đơn vị (単位, luôn phải có, luôn ép về 5 option chuẩn + set dropdown) và cột bổ sung (chỉ
   dịch phần khác Điều kiện chung).
6. Áp dụng format theo `references/formatting.md`: vertical align giữa, font Arial, horizontal align
   trái trừ 2 cột pull-down, **wrap_strategy WRAP cho toàn bộ cell** (bắt buộc, không được quên — thiếu
   bước này làm nội dung nhiều dòng bị ẩn/tràn), **màu header đúng theo spec JP gốc** (D0E0E3/F6B26B/
   F4CCCC), **dòng 1+2 header CENTER cho CẢ 3 SHEET** (`format_rules.json` mục
   `header_rows_center_all_sheets`), **viền bảng (border) cho TOÀN BỘ vùng có dữ liệu của CẢ 3 SHEET**
   (`format_rules.json` mục `table_border_all_used_cells` — KHÔNG chỉ Điều kiện chung), và **set độ rộng
   cột riêng theo mục đích** (không để mặc định bằng nhau). Với item có nội dung export dài tách theo
   nhiều phần rõ ràng (ví dụ theo Workform) — chia đoạn + bold tiêu đề phụ theo
   `references/hangmuc-tinh-luong.md` mục "Nội dung export ① dài..." bằng `scripts/apply_rich_text.py`
   (KHÔNG dùng MCP `format_cells`/`update_sheet_values` cho phần cần bold từng phần trong 1 cell — xem
   `references/setup-oauth.md` nếu máy chưa từng chạy script này).
7. **MANDATORY — 2 script tự-kiểm, không chỉ "tự kiểm bằng mắt"**:
   - **Từ vựng + lỗi gõ dấu**: lấy **TOÀN BỘ** nội dung vừa dịch (không tự chọn 1 đoạn — dễ bỏ sót đúng
     cell có lỗi; dump hết kết quả `get_sheet_values` của mọi sheet/range đã ghi), lưu ra 1 file tạm
     rồi chạy:
     ```bash
     python <skill-dir>/scripts/validate_translation_snapshot.py --fix <file_tạm>
     ```
     `--fix` tự sửa ngay các rule đơn giản (1-1, không cần đọc ngữ cảnh) và in ra đã sửa gì; các rule
     còn lại (cần đọc ngữ cảnh, hoặc nghi vấn lỗi gõ dấu từ `diacritics_check.py`) vẫn báo FAIL kèm gợi
     ý — tự sửa tay rồi ghi lại vào Google Sheet, sau đó chạy lại **không có `--fix`** để xác nhận PASS.
   - **Header CENTER + font + row_count trim**: gộp kết quả `get_cell_formats` (ít nhất dòng 1-2 mọi
     sheet) và `list_sheets` của spreadsheet đích vào 1 file JSON theo đúng khuôn ở đầu
     `scripts/validate_format_snapshot.py`, rồi chạy:
     ```bash
     python <skill-dir>/scripts/validate_format_snapshot.py <file.json>
     ```
     PASS mới qua bước 8. Cả 2 script tự tìm `references/rules/*.json` theo vị trí tương đối của chính
     nó — không cần truyền đường dẫn. **Viền bảng vẫn KHÔNG script nào kiểm được** (`get_cell_formats`
     không trả về thông tin border) — đây là hạn chế thật của tool, không phải do quên viết script;
     phần này vẫn phải tự kiểm bằng mắt theo `references/checklist.md`.
8. Tự review theo `references/checklist.md` trước khi báo hoàn thành.
9. Báo lại BA: file/sheet đã dịch, điểm nào không chắc (case chưa gặp, category lệch chuẩn...), KHÔNG
   tự quyết khi gặp case mới ngoài phạm vi các file reference.
10. **MANDATORY, mỗi khi BA sửa lại kết quả (review vòng 2+)**: mọi điểm BA chỉ ra — dù BA nói "đã
   review rồi"/"spec mẫu trước đã có" hay hoàn toàn mới — PHẢI được ghi thẳng vào
   `references/rules/vocabulary.json` (hoặc `format_rules.json`/`categories.json`/`colors.json` nếu
   đúng loại) **ngay trong lượt trả lời sửa lỗi đó**, không lùi lại "để sau". Sửa đúng trên Google Sheet
   thật là chưa đủ — sheet là sản phẩm giao, không phải nơi lưu rule; ticket kế tiếp sẽ lặp lại đúng lỗi
   nếu rule không được ghi lại (xem `references/changelog.md` mục "Ticket #4 vòng 2" — gần như toàn bộ
   lỗi BA chỉ ra ở vòng 2 là kiến thức cũ chưa từng được ghi vào file skill). Nếu 1 rule ĐÃ có trong
   `vocabulary.json` nhưng lại SAI giá trị (không phải thiếu rule) — sửa giá trị đó, và nếu rule đó có
   `auto_fixable: true`, ưu tiên kiểm tra lại xem rule sai đó có đang được auto-fix áp nhầm vào chỗ khác
   không (rule sai + auto_fixable nguy hiểm hơn không có rule, vì tạo cảm giác an toàn giả).

Smoke test (khi sửa script, không phải bước bắt buộc mỗi ticket):
`python <skill-dir>/scripts/test_validate_translation_snapshot.py`,
`python <skill-dir>/scripts/test_diacritics_check.py`,
`python <skill-dir>/scripts/test_validate_format_snapshot.py`,
`python <skill-dir>/scripts/test_apply_rich_text.py`

## Ví dụ ngắn (minh hoạ, số liệu đã ẩn danh)

Input: link spec JP gốc có sheet `全体条件` với dòng `#12 | 勤務区分毎の割増 | 勤務日・明け：125...` và
sheet `給与連携項目一覧` với dòng item `100/100` mô tả logic OT theo daytype.

Output đúng chuẩn skill này:
- `Điều kiện chung` dòng #12: category cố định **"Count xx/100"**, nội dung dịch lại kiểu
  `Daytype working / open: 125\nDaytype office, legal: 135\n...` (không dịch word-by-word, dùng daytype
  dạng ngắn theo `terminology.md`).
- `Hạng mục tính lương` giữ tên sheet JP nguyên vẹn; dòng `100/100` giữ mã hệ số OT không dịch, chỉ dịch
  phần diễn giải logic sang VN; cột `単位` luôn có giá trị thuộc 1 trong 5 option JP chuẩn kèm dropdown.

## Giới hạn đã biết (chưa có rule chuẩn, cân nhắc hỏi BA nếu gặp)

- **Chỉ dịch JP→VN, chỉ đúng 1 loại spec (AT0060 給与連携)** — không tự suy rộng ra spec Attendance khác
  hay hướng dịch ngược lại. Muốn dùng cho spec khác phải viết skill/rule riêng, không chỉnh tham số được.
- **Viền bảng (border) không có cách kiểm tự động** — `get_cell_formats` (tool đang dùng) không trả về
  thông tin border, nên bước này bắt buộc luôn phải tự kiểm bằng mắt (xem `checklist.md` mục C.21), khác
  với header-align/font/row-count đã có script tự kiểm.
- **`scripts/apply_rich_text.py` cần OAuth riêng** (không dùng chung được với quyền MCP Google Sheets tổ
  chức đang cấp cho phần còn lại của skill) — xem `references/setup-oauth.md` nếu máy mới chưa từng chạy.
- Danh sách đầy đủ mã hệ số OT (`xx/100`) và WTT code chuẩn toàn hệ thống (không phụ thuộc bệnh viện) —
  hiện chỉ có bảng tổng hợp sơ bộ ở `terminology.md` mục 4.
- Quy tắc quyết định khi nào tách nhiều sheet `Hạng mục tính lương` cho 1 bệnh viện (theo jobtype,
  workform, nhóm phụ cấp...) — hiện chỉ thấy qua 1 case thực tế, chưa có quy tắc rõ.

Lịch sử phát triển rule + lý do từng thay đổi: xem [`references/changelog.md`](references/changelog.md)
(không cần đọc để dịch ticket mới).
