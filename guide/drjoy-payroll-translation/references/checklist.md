# Checklist trước khi báo hoàn thành 1 file dịch AT0060

Chia theo 3 nhóm để dễ tra khi cần đúng lúc (không phải đọc tuần tự 1 lần) — nhóm A/B khi đang dịch nội
dung, nhóm C khi format xong, nhóm D là bước cuối trước khi báo BA. Cột **Cách kiểm** ghi rõ mục nào đã
có script tự động (chạy 1 lệnh là biết đúng/sai ngay), mục nào vẫn phải tự kiểm bằng mắt (và tại sao —
đa số là hạn chế thật của tool, không phải do chưa viết script).

## A. Phạm vi & nội dung dịch

| # | Kiểm | Cách kiểm |
|---|------|---|
| 1 | Chỉ dịch đúng 3 sheet: `Điều kiện chung` (全体条件), `Hạng mục tính lương` (給与連携項目一覧...), `Bảng pattern` (割増パターン表) — không đọc/dịch sheet khác trong spec JP gốc | Tự kiểm bằng mắt (đối chiếu tên sheet JP gốc) |
| 2 | `Điều kiện chung`: 31 category đúng tên VN cố định (xem `zentai-jouken.md`), category #2 = "WorkReportExcel"; chỉ dịch nội dung câu trả lời, bỏ hẳn cột hướng dẫn nội bộ JP (記載例/補足等/選択肢) | Tự kiểm bằng mắt (đối chiếu `rules/categories.json`) |
| 3 | `Hạng mục tính lương`: tên sheet giữ nguyên JP; cột "Tên hạng mục" song ngữ `{JP}\n{VN}`; cột `Đơn vị` (単位) header dịch, **giá trị bên trong MỖI DÒNG ITEM THẬT luôn ép về 1 trong 5 option JP chuẩn** (時刻/時間/回数/スタッフ情報/その他, theo quy tắc quyết định ở `hangmuc-tinh-luong.md` mục "Cột đơn vị") + có data validation dropdown — **KHÔNG chỉ set dropdown validation rồi để cột trống**: lỗi thật đã xảy ra ở Ticket #4 (set dropdown xong nhưng quên điền giá trị cho từng item, xem `changelog.md` Ticket #4 vòng 4) — set dropdown và điền giá trị là 2 việc TÁCH BIỆT, làm 1 việc không tự động làm xong việc kia | `validate_translation_snapshot.py` (kiểm 5 option nếu snapshot dạng JSON có key `単位`/`Đơn vị`) — script KHÔNG tự phát hiện được cột để TRỐNG hoàn toàn, phải tự kiểm bằng mắt là mọi dòng item thật đều có giá trị |
| 4 | Cột "bổ sung" (Nội dung export②): đã để trống phần trùng với Điều kiện chung, chỉ dịch phần khác biệt; nếu sheet không có cột này thì bỏ qua, không tự thêm | Tự kiểm bằng mắt |
| 5 | Mã hệ số OT viết `xx/100` (không phải `xxx/100`), giữ nguyên không dịch | `validate_translation_snapshot.py` (rule `ot-code-format`) |
| 6 | Template month/day dùng đúng tên "Template month" / "Template day" | Tự kiểm bằng mắt |
| 7 | Văn phong "Nội dung export ①" theo khuôn mẫu chuẩn (Export là.../Số giờ actual.../Số lần set plan.../※ ghi chú/VD: input→output) — không dịch nguyên câu JP; daytype trong câu viết dạng ngắn thường (working/open/office/legal/non working); `明け`→"open"; `勤務種類コード`→"WTT code"; mã số khác→"code" | `validate_translation_snapshot.py` (nhiều rule cụ thể) + tự kiểm văn phong tổng thể |
| 8 | `Bảng pattern`: giữ nguyên mã hệ số OT, chỉ dịch nhãn hàng/cột và chú thích ngày lễ | Tự kiểm bằng mắt |
| 9 | Cột `Bổ sung`/`Format`/`Estimate` đã dịch sang VN, `Giá trị min` đã đổi `空欄`→"Blank"; chỉ `Đơn vị` (単位) giữ JP — chi tiết bảng cột xem `hangmuc-tinh-luong.md` | Tự kiểm bằng mắt |
| 10 | Đã kiểm tra `strikethrough` bằng `get_cell_formats` **TRƯỚC KHI dịch** (không phải sau) — không dịch theo nội dung bị gạch ngang | Tự chạy `get_cell_formats` — không có script đọc sẵn (dữ liệu strikethrough chỉ có ý nghĩa trong bối cảnh spec JP gốc lúc đó, không tách được thành rule cố định) |
| 11 | `Điều kiện chung` category #1 = "Tên bệnh viện" (không phải "Bệnh viện"); category #4 (Workform) dùng gloss theo `rules/vocabulary.json` (category `workform`); category #5 (Jobtype) chỉ để JP, không thêm gloss VN; category #29 giữ nguyên JP (tên template thật), KHÔNG dịch sang câu tiếng Việt | Tự kiểm bằng mắt (đối chiếu `categories.json`) |
| 12 | Workform gloss (`rules/vocabulary.json` category `workform` — đã tra cứu TRƯỚC khi dịch, không đợi validator), band label "Đêm/Ngoài đêm" → "Ban đêm/Ban ngày" (`format_rules.json` mục `time_band_labels`), và viết hoa đầu ý sau `:`/xuống dòng/`+` đầu dòng (`format_rules.json` mục `sentence_start_capitalization`) đã áp dụng ĐỒNG NHẤT cho MỌI sheet trong file — KHÔNG chỉ 1 sheet | `validate_translation_snapshot.py` (rule `old-workform-gloss-*`, `ngoai-dem-leftover`, `dem-band-label-leftover`) |
| 13 | Không còn từ nào nghi lỗi gõ dấu tiếng Việt (encoding-corruption) | `validate_translation_snapshot.py` (đã wire `diacritics_check.py` — chạy 1 lệnh là có luôn, không cần gọi riêng) |

## B. Sheet `Summary`

| # | Kiểm | Cách kiểm |
|---|------|---|
| 14 | Đã tạo sheet `Summary` ở vị trí đầu (Spec JP/Q&A/OfficeId/ID/PW theo mẫu cố định trong `SKILL.md`) — OfficeId/ID/PW để trống nếu chưa có, không tự bịa | Tự kiểm bằng mắt |
| 15 | `Spec JP:` là nút `HYPERLINK` 1 dòng, label = ĐÚNG TÊN FILE/tên spreadsheet JP gốc (xem `format_rules.json` mục `spec_link_label`) — KHÔNG dùng caption chung cố định, không dán link dài | `validate_translation_snapshot.py` (rule `hyperlink-label-old` bắt nếu còn dùng caption cũ) |
| 16 | Sheet `Summary` **KHÔNG bị trim** `row_count`/`column_count` — giữ nguyên mặc định Google Sheet mới tạo (khác với 3 sheet dịch, xem mục C.19) | `validate_format_snapshot.py` (dump `list_sheets`) |

## C. Format thị giác

| # | Kiểm | Cách kiểm |
|---|------|---|
| 17 | Font Arial, vertical align MIDDLE, horizontal align LEFT (trừ 2 cột pull-down `Vượt quá 60h`/`Đơn vị` → CENTER), **wrap_strategy WRAP cho toàn bộ cell nội dung** | `validate_format_snapshot.py` (font); wrap/align-mặc-định vẫn tự kiểm bằng mắt (script chỉ kiểm đúng phần đã khai báo rule cụ thể) |
| 18 | Màu header đúng theo spec JP gốc (D0E0E3/F6B26B/F4CCCC cho Hạng mục tính lương, FDE9D9 cho Điều kiện chung) | Tự kiểm bằng mắt (`get_cell_formats` có trả `backgroundColor`, nhưng màu "đúng theo spec gốc" cần đối chiếu tay với JP gốc mỗi ticket) |
| 19 | Dòng 1 + dòng 2 (header) của **MỌI sheet** (không chỉ Điều kiện chung) đã horizontal_alignment CENTER cho toàn bộ cột có header (xem `format_rules.json` mục `header_rows_center_all_sheets`) | `validate_format_snapshot.py` |
| 20 | Dòng 1 (title, đứng trước bảng thật ở `Điều kiện chung`/`Bảng pattern`) bold + `wrap_strategy OVERFLOW_CELL` + KHÔNG có viền dọc | Tự kiểm bằng mắt (viền không kiểm được qua tool) |
| 21 | Viền bảng (border) đã áp cho **TOÀN BỘ vùng có dữ liệu của CẢ 3 sheet** (Điều kiện chung, mỗi sheet Hạng mục tính lương, Bảng pattern) — không chỉ Điều kiện chung | **Tự kiểm bằng mắt — bắt buộc, không có script nào kiểm được** (`get_cell_formats` không trả về thông tin border, đây là hạn chế thật của tool MCP đang dùng) |
| 22 | Độ rộng cột đã set riêng theo mục đích (không để mặc định bằng nhau) | Tự kiểm bằng mắt |
| 23 | Với item nội dung dài tách nhiều phần rõ ràng (theo Workform...): đã chia đoạn + bold tiêu đề phụ bằng `scripts/apply_rich_text.py` (không dùng MCP `format_cells` cho phần này) | Tự kiểm bằng mắt (đọc lại `textFormatRuns` qua Sheets API nếu cần chắc chắn) |

## D. Bước cuối — trước khi báo hoàn thành (bắt buộc, không bỏ qua)

| # | Kiểm | Cách kiểm |
|---|------|---|
| 24 | Không còn dòng nào trong sheet hoàn toàn không có data ở `Điều kiện chung`/mỗi sheet `Hạng mục tính lương`/`Bảng pattern` (đã trim `row_count` sát vùng có data) — **ngoại lệ: KHÔNG áp cho `Summary`** (xem mục B.16) | `validate_format_snapshot.py` (dump `list_sheets`) |
| 25 | Đã export **TOÀN BỘ** nội dung vừa dịch (không chọn lọc 1 đoạn) ra 1 file snapshot, chạy `python scripts/validate_translation_snapshot.py --fix <file>` rồi chạy lại KHÔNG có `--fix` để xác nhận PASS | `validate_translation_snapshot.py` |
| 26 | Đã gộp dump `get_cell_formats` (header mọi sheet) + `list_sheets` vào 1 file JSON, chạy `python scripts/validate_format_snapshot.py <file.json>` để xác nhận PASS | `validate_format_snapshot.py` |
| 27 | Đã đọc trực tiếp `references/rules/vocabulary.json`, `categories.json`, `colors.json`, `format_rules.json` khi dịch/format ticket này (không chỉ nhớ lại từ ticket trước) | Tự xác nhận — không có script kiểm được việc "đã đọc" |
