# Evidence log — Mode B chạy thật trên ticket thật (không phải unit test)

> Mục đích: bằng chứng khách quan cho việc chấm điểm skill (`skill-review`/`ai-skills-hub`).
> Khác với `fail-cases.md` (ghi lỗi để tránh lặp lại), file này ghi **kết quả đã verify PASS**
> trên ticket Redmine thật + Sheet thật — không phải giả lập, không phải chỉ unit test.
> Cách verify mỗi lần: đọc lại Sheet qua API thô (`textFormatRuns`, `dataValidation`, `columnMetadata`),
> không chỉ tin log CLI — vì đã có tiền lệ log báo "thành công" trong khi dữ liệu thật bị lệch (#273663, 2026-08-19).
>
> **Rà soát 2026-08-27:** đã gỡ **Log #4** cũ (`#276987` payroll Hướng A) — ticket đó là **AI Skill Test** (không phải ticket thật, trái tôn chỉ file này), timing đã tự đánh dấu "không dùng làm mẫu skill" (downtime mạng), và đã bị **Log #11** (`#276888`, ticket thật, cùng pattern) thay thế hoàn toàn. Bài học "viết nhầm khung Hiện tại/Update ở Hướng A" chuyển sang [`fail-cases.md`](fail-cases.md) FC-09. Số thứ tự **không đánh lại** (giữ nguyên Log #1–3, #5–11) để không phá cross-reference ở `timing-log.md`/`impact-log.md`.

---

## Log #1 — REQ **chưa từng Approved** (In Progress) → Q&A Resolved → sửa thẳng, không tạo cột Update

| | |
| - | - |
| **Ngày** | 2026-08-21 |
| **Ticket** | [#269855](https://redmine.famishare.jp/issues/269855) — AT0001/AT0000/AP9014, 2 REQ, cả 2 Status **In Progress** |
| **Trigger** | Q2 trên Sheet `2.Q&A` chuyển **Resolved** (JP xác nhận bỏ tooltip cảnh báo), Q1 vẫn **Doing** |
| **Hành động** | Áp Q2 vào Description REQ#1 + REQ#2 (bỏ bullet tooltip, xoá text "chờ chốt Q&A #2"); Q1 giữ nguyên đúng rule "Doing → không update" |
| **Kỳ vọng (rule chốt BA 2026-08-21)** | REQ chưa từng Approved → không tạo cột Update, không cần `--allow-req` |
| **Kết quả thật** | `validate_requirements.py` → PASS 0 warning · CLI in đúng `"khong REQ nao doi so voi lan sync truoc -> khong tao cot Update moi"` · Sheet **1.REQ** chỉ còn 6 cột gốc, không có cột `Update yyyy/mm/dd` nào · `check_md_sheet_sync.py` → khớp hoàn toàn · `.skill-state.json` migrate đúng `locked: false` cho cả 2 REQ (khớp Status In Progress) |
| **Số vòng sửa cần** | **0** — chạy đúng ngay lần đầu (sau khi tự phát hiện + sửa 1 lỗi fallback default trong `snapshot_locked()` TRƯỚC khi chạy, không phải sửa sau khi chạy sai) |

---

## Log #2 — REQ **đã Approved** → có Q&A mới → tạo cột Update + track-changes + guard `--allow-req`

| | |
| - | - |
| **Ngày** | 2026-08-21 |
| **Ticket** | [#273663](https://redmine.famishare.jp/issues/273663) — REQ#6 (AT0022 承認), Status **Approved** từ 2026-07-30 |
| **Trigger** | Q17, Q18, Q19 trên Sheet `2b.Q&A (JP-VN)` — cả 3 Status **Done**, cùng 1 luồng logic (hoàn quỹ 失効済残数 khi 非承認); Q19 supersede Q18 (descope case setting OFF) |
| **Hành động** | Đọc kỹ cả 3 Q, nhận diện Q19 chốt lại/thu hẹp phạm vi Q18 (không áp nguyên văn Q18) — thêm đúng 1 bullet + 1 sub-bullet ví dụ số cụ thể vào REQ#6; không sửa REQ#7 dù Q17-19 gắn nhãn 画面ID `AT0073` (vì nội dung thực chất thuộc AT0022, đã lý giải trong `qa-proposed.md`) |
| **Kỳ vọng** | REQ#6 đã Approved → tạo cột `Update 2026/08/21` mới; ô Update của REQ#6 hiện track-changes (bullet cũ gạch+xanh, bullet mới + sub-bullet ví dụ xanh không gạch); các REQ#1-5,7 không đổi → `Giữ nguyên`; guard `--allow-req 6` không bị chặn (đúng REQ đang sửa) |
| **Kết quả thật (verify qua API thô, không chỉ tin log)** | Cột `Update 2026/08/21` được tạo đúng cạnh cột `Update 2026/08/19` cũ (không đụng cột cũ) · độ rộng 536px khớp cột Description · `dataValidation: None` (không dính dropdown Priority) · `textFormatRuns` xác nhận đúng: bold tiêu đề/`Hiện tại:`/`Update:`, bullet 非承認 cũ struck+blue (idx 721), bullet mới + sub-bullet ví dụ blue-không-gạch (idx 902, 1252), phần còn lại (kể cả bullet `Flow reject` ngay sau) vẫn đen · REQ#1-5, #7 đúng `Giữ nguyên` · `check_md_sheet_sync.py` → khớp hoàn toàn |
| **Số vòng sửa cần** | **2 lỗi nhỏ, BA phát hiện sau khi xem Sheet** — (1) header cột Update không bold (script header cell chưa set bold, chỉ có 5 cột header gốc mới bold sẵn từ template); (2) trong bullet mới viết, giữ nguyên「失効済（đã hết hiệu lực）」thay vì áp đúng thuật ngữ đã chốt「đã thu hồi」cho phần chữ mới — do tôi ưu tiên nhất quán với wording cũ trong CÙNG bullet thay vì áp đúng rule "chữ mới viết dùng thuật ngữ mới". Đã sửa cả 2: thêm `bold=True` cho header cột Update trong `plain_cell()`/`append_new_update_column_requests`; đổi đúng 2 chỗ `失効済（đã hết hiệu lực）`→`失効済（đã thu hồi）` trong phạm vi bullet vừa sửa (không đụng bullet khác trong REQ#6 chưa thuộc phạm vi Q17-19). Verify lại bằng API thô sau khi sửa: cả 2 header (cột cũ 08/19 + cột mới 08/21) đều bold; nội dung/màu bullet 非承認 đúng như kỳ vọng. |

---

## Log #3 — REQ **chưa từng Approved** + Q&A **một phần Done** → sửa thẳng, không cột Update; Q còn New giữ nguyên

| | |
| - | - |
| **Ngày** | 2026-08-21 |
| **Ticket** | [#272614](https://redmine.famishare.jp/issues/272614) — AT0073 Dayoff Report 出力単位, 2 REQ, cả 2 Status **In Progress**（`locked: false`） |
| **Trigger** | BA lệnh Mode B + đo evidence; Sheet `2.Q&A`: Q1/Q3/Q4/Q5 **Done**（片桐）, Q2 vẫn **New** |
| **Hành động** | Áp Q1 (phạm vi 3 loại 休暇簿), Q3 (tên file + tên sheet), Q4 (text label `1ファイルにまとめる`), Q5 (giữ 出力単位 khi đổi 帳票種別) vào Description REQ#1; **không** đụng bullet chờ Q2; **không** sửa REQ#2 |
| **Kỳ vọng (rule chốt BA 2026-08-21)** | REQ chưa từng Approved → không tạo cột Update; Q Status New → không áp |
| **Kết quả thật** | `validate_requirements.py` → PASS (1 WARN domain PDF sẵn từ Mode A) · sync `1.REQ` → `da doc lai Sheet — khop voi .md` · `check_md_sheet_sync.py` → **OK khớp hoàn toàn** · Sheet vẫn 6 cột gốc, **không** có cột `Update yyyy/mm/dd` · Notes REQ#1 đổi thành `Chờ Q2 chia sheet` · `.skill-state.json` giữ `locked: false` |
| **Agent wall-clock** | **~3 phút**（11:09:18→11:11:48 JST）— xem `timing-log.md` |
| **BA review (touch time)** | **~5 phút** — BA tự báo sau Log #3; nội dung đúng, chỉnh format/ngắn gọn (5 điểm review 2026-08-21) |
| **Số vòng sửa cần** | **1** — BA review → sửa REQ#1/#2 (bỏ bullet thừa, tách bullet, thống nhất phạm vi, cập nhật rule skill §Viết ngắn gọn) |

---

## Log #5 — Mode A **điều tra sạch** + **Preview Gate**（DISPLAY-LOGIC-UNIFY）

| | |
| - | - |
| **Ngày** | 2026-08-21 |
| **Ticket** | [#276997](https://redmine.famishare.jp/issues/276997) — AT0001/AT0000/AP9014, 2 REQ, Profile **M** |
| **Trigger** | BA lệnh Mode A + đo thời gian; yêu cầu **không tham chiếu** REQ/Q&A ticket khác (#269855) để đánh giá khách quan |
| **Hành động** | Phase B từ Redmine + code + mapping → preview REQ/Q&A trong chat → BA OK → ghi `docs/tickets/276997/` + sync Investigation mới |
| **Kỳ vọng** | Preview Gate: không ghi file trước OK · REQ tóm tắt Case A (chờ Q1–Q4) · validate PASS · sync khớp |
| **Kết quả thật** | `validate_requirements.py` PASS · `validate_qa.py` PASS · sync `1.REQ` + `2.Q&A`（4 Q, Status New, High tô đỏ）· `check_md_sheet_sync.py` OK · Investigation: [AI Skill Test_#276997](https://docs.google.com/spreadsheets/d/14A3i7ZIj7XEJ8Z4oPVFe-7PdAbiKc_bOdc7_3Q8J7xI/edit) |
| **Agent wall-clock** | Preview **~3′17″**（13:18:08→13:21:25）· Mode A hoàn chỉnh **~7′**（13:18:08→13:25:02, gồm chờ BA OK + ghi/sync） |
| **Số vòng sửa cần** | **0** sau khi BA OK preview — ghi đúng 1 lần, validate/sync PASS ngay |

---

## Log #6 — Mode A **Bug**（Profile S — `1.VN_Report`）

| | |
| - | - |
| **Ngày** | 2026-07-31 |
| **Ticket** | [#273987](https://redmine.famishare.jp/issues/273987) — clone test [#258633](https://redmine.famishare.jp/issues/258633), AT0049 import CSV, Profile **S** |
| **Trigger** | BA lệnh「Phân tích ticket #273987」— test nhánh Bug Mode A |
| **Hành động** | Router Bug → ghi Sheet `1.VN_Report` mục **1.1, 1.2, 2** + backup `docs/tickets/273987/bug-report.md` — **không** `requirements.md`, **không** Q&A `2b` |
| **Kỳ vọng** | Mode A chỉ auto 1.1+1.2 (+ mục 2 có căn cứ); không auto 3.x/4; không thuật ngữ nội bộ skill trên Sheet |
| **Kết quả thật** | Sheet [Test AI Skill — 1.VN_Report](https://docs.google.com/spreadsheets/d/1RVhg30PuTFY-946-O_sMWpKh_hdDOWgiXUyz7uhoYIw/edit?gid=1030643857#gid=1030643857) có 1.1+1.2+2 · backup repo khớp nội dung cuối · BA xác nhận OK sau vòng 3 |
| **Agent wall-clock** | Draft đầu **~9 phút**（17:56→18:05 JST, transcript）· Wall-clock hoàn chỉnh **~21 phút**（17:56→~18:17, gồm 3 vòng BA sửa format Sheet） |
| **Số vòng sửa cần** | **3** — BA review: bỏ `**`; mỗi ý = một hàng Sheet; tách 1.1/1.2; bỏ「Không hỏi」/ web-mobile thừa; **Employee code** + **user**; layout dòng trắng giữa tiêu đề các phần → rules ghi vào `bug-template.md` |

---

## Log #7 — Mode A **Bug**（ticket production — có mục 1.3）

| | |
| - | - |
| **Ngày** | **2026-08-20**（BA xác nhận ngày test） |
| **Ticket** | [#250743](https://redmine.famishare.jp/issues/250743) — Bug AT0049 import CSV, tháng chưa có data setting AT0026, lỗi hiển thị AT0051 |
| **Trigger** | BA test skill Bug trên ticket production (không phải clone test) |
| **Hành động** | Ghi Sheet `1.VN_Report` mục **1.1, 1.2, 1.3** (+ mục 2 chưa điền xong placeholder) |
| **Kỳ vọng** | Nhánh Bug; có thêm **1.3** mô tả MSG lỗi kỳ vọng cho khách |
| **Kết quả thật** | Sheet [1.VN_Report](https://docs.google.com/spreadsheets/d/1_wljDoECEpzi_z1Y0QnVEgmCYPbMd19SRlxw9RSPsp8/edit) có nội dung 1.1–1.3 (cột D) · Lần đầu thêm 1.3 bị lỗi layout Sheet → ghi vào `bug-template.md` §Thêm mục mới + `insert_sheet_rows.py` |
| **Wall-clock (gen + BA review)** | **~10 phút** — BA tự báo; không tách agent/review riêng; **không** có transcript timestamp trong repo |
| **Số vòng sửa cần** | **Ít hơn #273987** — BA báo tổng ~10′ (so với ~21′ / 3 vòng ở Log #6); lỗi layout 1.3 đã được rule hoá sau lượt này |

**So sánh Bug test:** #273987 = lượt đầu codify rule format (~21′) · #250743 = lượt sau, có mục 1.3, nhanh hơn (~10′ tổng).

---

## Log #8 — Mode A hoàn tất bước còn dang dở: sync Q&A JP lên tab `2.Q&A` gộp（sau khi REQ đã Preview Gate OK từ hôm trước）

| | |
| - | - |
| **Ngày** | 2026-08-25 (Mode A draft + Preview Gate gốc: 2026-08-24) |
| **Ticket** | [#277857](https://redmine.famishare.jp/issues/277857) — AI Skill Test, AT0073 年間出勤簿 8 điểm cải chỉnh, BV 北海道大学病院, Profile **L**, Nhánh B |
| **Trigger** | BA lệnh「Dùng skill phân tích tiếp ticket #277857, đo thời gian + evidence」— khi mở lại thấy `requirements.md`/`qa-proposed.md` đã ghi + `1.REQ` đã sync từ 2026-08-24, nhưng tab `2.Q&A` trên Investigation **chưa** có nội dung (chỉ có header + số thứ tự trống) |
| **Hành động** | Không lặp lại Phase A/B/C (đã xong hôm trước, có `meta.md` + `.skill-state.json`) — verify state hiện tại (`validate_requirements.py`, `validate_qa.py`, `check_md_sheet_sync.py`) rồi chỉ chạy nốt bước ghi 10 câu `質問_JP` vào tab `2.Q&A` (gộp — để trống `質問_VN` theo `investigation-qa-sync.md` §Tab Q&A) + `color_qa_priority.py` |
| **Kỳ vọng** | `validate_requirements.py` PASS trước; `validate_qa.py` PASS/WARN-only trước khi ghi Sheet; tab gộp chỉ ghi cột JP; High tô đỏ sau `color_qa_priority.py` |
| **Kết quả thật (verify qua API thô)** | `validate_requirements.py` → **PASS (0 warning)** · `validate_qa.py` → **PASS (1 warning)** — lặp mẫu kết câu 「てよいですか」ở Q6/Q7 (WARNING, không chặn ghi Sheet) · `check_md_sheet_sync.py` → **OK khớp hoàn toàn** (8 REQ, không lệch) · `list_sheets` xác nhận Investigation chỉ có tab gộp `2.Q&A` (không có `2a`/`2b`) → đúng nhánh "gộp" · `update_sheet_values` ghi `'2.Q&A'!B3:N12` — 10 hàng × 13 cột (130 ô), cột `質問_VN` để trống đúng rule, `スターテス` = `New` cả 10 hàng · `color_qa_priority.py` in `"to mau 10 o Priority tren tab '2.Q&A'"` |
| **Agent wall-clock (bước còn lại, không tính Mode A gốc hôm trước)** | **~2 phút 40 giây**（12:39:33→12:42:13 JST — đọc 5 file reference bắt buộc + get_issue Redmine + verify 3 script + ghi Sheet + tô màu） |
| **Số vòng sửa cần** | **0** — không phải chạy lại Mode A, chỉ hoàn tất đúng 1 bước còn thiếu, không phát sinh lỗi mới |
| **Giới hạn cần biết khi chấm** | Đây **không phải** mẫu Mode A đầy đủ end-to-end (đã tách thành 2 lượt: draft+Preview Gate hôm 2026-08-24 ~9′05″ theo `meta.md`, sync Q&A hôm sau ~2′40″) — không cộng gộp 2 số này thành 1 mẫu "Mode A ~12 phút" vì có khoảng nghỉ giữa 2 lượt (không phải làm liên tục); ghi tách để không làm sai lệch bảng median Profile L |

---

## Log #9 — Sửa đa dạng hoá mẫu kết câu Q&A sau WARNING (#277857)

| | |
| - | - |
| **Ngày** | 2026-08-25 |
| **Ticket** | [#277857](https://redmine.famishare.jp/issues/277857) |
| **Trigger** | Sau Log #8, `validate_qa.py` báo WARNING「Q6, Q7 lặp cùng 1 cách kết câu hỏi «てよいですか。»」— BA lệnh「Sửa đa dạng hoá luôn đi」 |
| **Hành động** | Đổi kết câu Q6 (`…優先してよいですか` → `…優先して問題ないですか`) và Q7 (`…進めてよいですか` → `…進めるという認識で合っていますか`) theo bảng mẫu đa dạng ở `writing-rules.md` §Trình bày câu hỏi JP; sửa `qa-proposed.md` trước, chạy `validate_qa.py` lại, rồi mới ghi đè `'2.Q&A'!K8:K9` trên Sheet cho khớp |
| **Kết quả thật** | `validate_qa.py` → **PASS (0 warning)**（từ 1 warning xuống 0）· `update_sheet_values` ghi đúng 2 ô K8, K9 (2 hàng × 1 cột) — không đụng cột/hàng khác |
| **Agent wall-clock** | **Không có mốc bắt đầu tách riêng** (BA lệnh ngay sau khi Log #8 kết thúc 12:42:13, xen giữa có 1 câu hỏi ngoài luồng không liên quan ticket) — hoàn tất lúc **12:47:09 JST**. Cận trên thô (12:42:13→12:47:09) ≈ **~5 phút**, **không** dùng làm mẫu chuẩn vì lẫn thời gian chờ giữa các lượt chat, không phải thời gian agent xử lý liên tục |
| **Số vòng sửa cần** | **0** — sửa đúng theo WARNING nêu, không phát sinh lỗi mới |

---

## Log #10 — Mode B nhiều vòng 追記 + áp dụng feedback sửa preview (#269855, 2026-08-26)

| | |
| - | - |
| **Ngày** | 2026-08-26 |
| **Ticket** | [#269855](https://redmine.famishare.jp/issues/269855) — AT0001/AT0000/AP9014, 2 REQ, cả 2 Status **In Progress** (`locked: false`) |
| **Trigger** | BA lệnh「Phân tích ticket này」— agent phát hiện đã có Mode A từ trước (2026-08-14~21), Sheet `2.Q&A` có Q1 (Done, nhiều vòng 追記 05-25→08-26) + Q2 (Done, đã áp trước đó nhưng chưa từng đánh dấu qua `qa_apply_tracker.py`) |
| **Hành động** | Đọc toàn bộ thread Q1 (nhiều đoạn 追記 chồng lên nhau trong cùng 1 cell JP lẫn VN) → trích đúng quyết định **cuối cùng** (không phải đoạn đầu); phát hiện lỗi cũ trong REQ draft (`Y` = "số lượng request" — sai, đúng phải là "số ngày/giờ đang request" theo tooltip khách viết); preview diff cho BA trước khi ghi (Preview Gate) → BA yêu cầu sửa 3 điểm về câu chữ (rõ nghĩa "tab không đủ điều kiện setting", đổi "cấu hình" → "setting", bỏ câu thừa "Mobile không hỗ trợ tooltip" + mô tả lại 2 dòng title/text theo đúng design đã trao đổi) → áp lại đúng 3 điểm, ghi file |
| **Kết quả thật** | `validate_requirements.py` → PASS (0 warning) · `sync_req_to_sheet.py` → khớp `1.REQ` (2 REQ, 4 ref docs, thêm 1 Reference Documents mới) · `check_md_sheet_sync.py` (gọi trực tiếp qua Python, không chỉ tin log) → `(True, [])` · `qa_apply_tracker.py mark 269855 --q 1 2 --req 1 2` → đánh dấu thành công, `status` sau đó trả về "CẦN ÁP: không có" |
| **Agent wall-clock (áp feedback BA → ghi xong, không tính vòng đọc+preview đầu)** | **~57 giây** (17:50:25→17:51:22 JST) — chỉ đo được đoạn "sửa theo 3 comment BA + validate + sync + mark + cập nhật qa-proposed.md/meta.md"; **không đo được** thời gian BA đọc preview + viết 3 comment (phía BA, ngoài tầm agent) |
| **Số vòng sửa cần** | **1** (đúng 3 điểm BA nêu, áp đúng lần đầu, không phát sinh lỗi mới sau khi sửa) |
| **Giới hạn cần biết khi chấm** | Không có timestamp cho toàn bộ phiên Mode B (từ lúc BA gõ "Phân tích ticket này" đến lúc preview sẵn sàng) — chỉ đo được đoạn cuối (áp revision). Không nên suy rộng con số ~57s thành "Mode B nhiều Q&A luôn nhanh" — ticket này Q1 có ~10 vòng 追記 phải đọc kỹ mới trích đúng quyết định cuối, phần đó tốn thời gian đọc hiểu nhiều hơn phần ghi file. |

---

## Log #11 — Mode A payroll Hướng A, ticket thật (#276888, 2026-08-27) — phân biệt với ticket AI Skill Test #276987 cùng bệnh viện

| | |
| - | - |
| **Ngày** | 2026-08-27 |
| **Ticket** | [#276888](https://redmine.famishare.jp/issues/276888) — AI Skill Test **không** phải prefix ở đây; đây là ticket **production thật** 「JP_AT0060_【和歌山県立医科大学】給与連携開発」, Profile **L** |
| **Trigger** | BA lệnh「Phân tích ticket #276888」+ đưa link spec tính lương (khác với link trong chính Description ticket trên Redmine) + yêu cầu đo thời gian |
| **Hành động** | Router → subject có `給与連携開発` → Hướng A (heuristic §A `payroll-req-mode.md`); verify Investigation `1.REQ`/`2.Q&A` trống (Nhánh B) qua Sheets API; tìm thấy ticket `#276987` (cùng bệnh viện) đã làm trước đó nhưng là **AI Skill Test** — dùng làm mẫu format, không copy nội dung mù quáng; verify sheet spec BA đưa đúng là file thật của #276888 (`list_sheets` → title spreadsheet = `#276888_JP_AT0060_Tính lương Wakayama`, khớp số ticket) trước khi đưa vào Reference; check tab `Điều kiện chung` — rỗng, xác nhận officeId/prefix chưa có sẵn trong spec → cần hỏi JP; preview REQ + Q&A đề xuất (Q1 officeId, Q2 prefix) cho BA — BA lệnh **bỏ phần Q&A**, tự hỏi JP riêng → chỉ ghi REQ + Reference, `qa-proposed.md` ghi lại 2 điểm còn mở dạng bảng tham khảo (không tạo Q trên Sheet) |
| **Kết quả thật** | `validate_requirements.py` → PASS (0 warning) · `sync_req_to_sheet.py` → khớp `1.REQ` (3 REQ, 1 ref doc) · verify độc lập qua `check_md_sheet_sync.check()` → `(True, [])` · **Không** ghi gì lên tab `2.Q&A` (đúng lệnh BA — khác mọi ticket trước, lần đầu Mode A payroll Hướng A **không kèm Q&A**) |
| **Agent wall-clock (toàn bộ, Start → ghi/sync xong sau BA OK)** | **~7 phút 51 giây** (15:01:42→15:09:33 JST) — gồm cả bước đọc ticket #276987 làm tham chiếu + verify chéo file spec đúng ticket, không chỉ riêng thao tác ghi |
| **Số vòng sửa cần** | **1** — BA yêu cầu bỏ Q&A khỏi preview gốc, agent áp đúng, không phát sinh lỗi khác |
| **Giới hạn cần biết khi chấm** | Mẫu **payroll Hướng A không Q&A** — khác mẫu payroll có Q&A trước đó (`#276987`, ticket AI Skill Test — xem `fail-cases.md` FC-09, không còn giữ làm Log riêng vì ticket giả + timing tự đánh dấu không dùng được). Không nên gộp 2 loại (có/không Q&A) khi tính trung bình timing, vì bước Q&A (gen + validate + sync + color) vốn chiếm một phần thời gian đáng kể. |

---

## Guard máy — bằng chứng chặn sửa ngoài phạm vi (FC-07)

| | |
| - | - |
| **Script** | `scripts/test_update_column.py` — 6 test case guard `--allow-req` |
| **Chạy** | `python scripts/run_all_tests.py` → section `test_update_column.py` PASS |
| **Kịch bản chặn** | REQ#2 đổi Description nhưng **không** khai `--allow-req 2` → `violations == ["2"]`, sync **không ghi Sheet** (exit 4) |
| **Kịch bản cho phép** | REQ đổi **nằm trong** `--allow-req` → không vi phạm |
| **REQ chưa Approved** | Đổi Description lần đầu sau Q&A → guard **không** chặn (không cần `--allow-req`) |
| **Liên hệ ticket thật** | FC-07 #273663 — find & replace hàng loạt sửa nhầm REQ#1–5; guard thêm sau sự cố |

Đây là **bằng chứng máy** (unit test fixture), bổ sung cho Log #2 (chạy đúng phạm vi, chưa kích hoạt chặn vì không vi phạm).

---

## Ý nghĩa cho việc audit vận hành

- Cả 2 luồng chính của Mode B (REQ chưa chốt / REQ đã chốt) đều có bằng chứng **chạy trên dữ liệu thật**, không phải kịch bản dựng. Log #3 là mẫu thứ 2 cho luồng **chưa Approved**（cùng pattern Log #1）, thêm bằng chứng **lọc Q từng phần** (Done vs New) và **timing Mode B đo bằng đồng hồ phiên**.
- Log #1 và Log #3 chạy đúng ngay lần đầu (0 vòng sửa). Log #2 sau khi chạy xong vẫn còn **2 lỗi nhỏ** BA phải tự phát hiện (header không bold; áp thuật ngữ mới chưa triệt để trong bullet vừa viết) — đã sửa cả 2, nhưng đúng nghĩa là **skill không tự phát hiện được**, BA phải xem kỹ Sheet mới thấy. Không nên làm tròn thành "0 vòng sửa" cho Log #2.
- Khác với lượt test đầu tiên trên #273663 (2026-08-19 đến 2026-08-20 — 3 vòng lỗi nặng hơn: lệch cột, dropdown/mất bold, sửa nhầm REQ ngoài phạm vi — xem `fail-cases.md` FC-07), các log ở trên xảy ra **sau khi** các fix đó đã vào code + có guard tự động, nên phản ánh đúng trạng thái **hiện tại** của skill — nhưng "hiện tại" vẫn còn phát sinh lỗi nhỏ mới ở Log #2 (khác loại với lỗi cũ), không phải đã hết lỗi hoàn toàn.
- **Giới hạn cần biết khi chấm:** guard `--allow-req` trong Log #2 không có REQ nào vi phạm để chặn thật (đúng REQ được khai từ đầu) — bằng chứng guard **thực sự chặn** một vi phạm vẫn chỉ đến từ ticket giả lập (`_test_scope`, dựng tay để test an toàn), chưa có ca vi phạm thật trên ticket thật. Log #3 không đi qua `--update-col`/`--allow-req` vì đúng rule không tạo cột Update.
- Log #5 bổ sung bằng chứng Mode A **Profile M** chạy điều tra độc lập + **Preview Gate** (0 vòng sửa sau OK) — phù hợp tiêu chí đánh giá khách quan skill trên ticket test mới.
- Log #6 bổ sung nhánh **Bug** (Profile S, `1.VN_Report`) — trước đó evidence thiếu tracker Bug; ghi nhận trung thực **3 vòng BA** sửa format (không làm tròn 0 vòng).
- Log #7 bổ sung Bug **ticket production** (#250743) với mục **1.3** + timing **~10 phút** gen+review (BA báo) — chứng minh skill nhanh hơn sau khi rule #273987 đã vào `bug-template.md`; đồng thời ghi nhận lỗi layout 1.3 dẫn tới `insert_sheet_rows.py`.
- Auto-run (lịch chạy tự động 9h/15h) vẫn **chưa bật**, không có bằng chứng nào ở đây liên quan cơ chế đó — các log trên đều là trigger tay (`Áp dụng Q&A #{id}` / Mode B theo lệnh BA).
