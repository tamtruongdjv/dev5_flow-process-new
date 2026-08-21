# Evidence log — Mode B chạy thật trên ticket thật (không phải unit test)

> Mục đích: bằng chứng khách quan cho việc chấm điểm skill (`skill-review`/`ai-skills-hub`).
> Khác với `fail-cases.md` (ghi lỗi để tránh lặp lại), file này ghi **kết quả đã verify PASS**
> trên ticket Redmine thật + Sheet thật — không phải giả lập, không phải chỉ unit test.
> Cách verify mỗi lần: đọc lại Sheet qua API thô (`textFormatRuns`, `dataValidation`, `columnMetadata`),
> không chỉ tin log CLI — vì đã có tiền lệ log báo "thành công" trong khi dữ liệu thật bị lệch (#273663, 2026-08-19).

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

## Log #4 — Mode A payroll **Hướng A**（overview REQ + spec link）

| | |
| - | - |
| **Ngày** | 2026-08-21 |
| **Ticket** | [#276987](https://redmine.famishare.jp/issues/276987) — AI Skill Test, 和歌山県立医科大学 給与連携開発, Profile **L**（~210 item spec） |
| **Trigger** | BA lệnh Mode A + đo thời gian |
| **Hành động** | Router payroll Hướng A → REQ **y hệt #265139** (3 dòng ngắn) + Reference 1 link spec + 2 Q&A |
| **Kỳ vọng** | REQ không Hiện tại/Update; không copy cột lương; validate PASS (payroll exception) |
| **Kết quả thật** | Lần 1: REQ sai format (Hiện tại/Update) — BA chỉnh lại theo #265139 · Lần 2: `validate_requirements.py` PASS · sync `1.REQ` khớp · timing gen thực **~4–5 phút** (BA xác nhận; ~4–5 phút mất mạng không tính) |
| **Agent wall-clock phiên** | 12:16→12:25 JST (**~9 phút** bao gồm downtime mạng — **không** dùng làm mẫu skill) |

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

## Ý nghĩa cho việc chấm điểm

- Cả 2 luồng chính của Mode B (REQ chưa chốt / REQ đã chốt) đều có bằng chứng **chạy trên dữ liệu thật**, không phải kịch bản dựng. Log #3 là mẫu thứ 2 cho luồng **chưa Approved**（cùng pattern Log #1）, thêm bằng chứng **lọc Q từng phần** (Done vs New) và **timing Mode B đo bằng đồng hồ phiên**.
- Log #1 và Log #3 chạy đúng ngay lần đầu (0 vòng sửa). Log #2 sau khi chạy xong vẫn còn **2 lỗi nhỏ** BA phải tự phát hiện (header không bold; áp thuật ngữ mới chưa triệt để trong bullet vừa viết) — đã sửa cả 2, nhưng đúng nghĩa là **skill không tự phát hiện được**, BA phải xem kỹ Sheet mới thấy. Không nên làm tròn thành "0 vòng sửa" cho Log #2.
- Khác với lượt test đầu tiên trên #273663 (2026-08-19 đến 2026-08-20 — 3 vòng lỗi nặng hơn: lệch cột, dropdown/mất bold, sửa nhầm REQ ngoài phạm vi — xem `fail-cases.md` FC-07), các log ở trên xảy ra **sau khi** các fix đó đã vào code + có guard tự động, nên phản ánh đúng trạng thái **hiện tại** của skill — nhưng "hiện tại" vẫn còn phát sinh lỗi nhỏ mới ở Log #2 (khác loại với lỗi cũ), không phải đã hết lỗi hoàn toàn.
- **Giới hạn cần biết khi chấm:** guard `--allow-req` trong Log #2 không có REQ nào vi phạm để chặn thật (đúng REQ được khai từ đầu) — bằng chứng guard **thực sự chặn** một vi phạm vẫn chỉ đến từ ticket giả lập (`_test_scope`, dựng tay để test an toàn), chưa có ca vi phạm thật trên ticket thật. Log #3 không đi qua `--update-col`/`--allow-req` vì đúng rule không tạo cột Update.
- Log #5 bổ sung bằng chứng Mode A **Profile M** chạy điều tra độc lập + **Preview Gate** (0 vòng sửa sau OK) — phù hợp tiêu chí đánh giá khách quan skill trên ticket test mới.
- Log #6 bổ sung nhánh **Bug** (Profile S, `1.VN_Report`) — trước đó evidence thiếu tracker Bug; ghi nhận trung thực **3 vòng BA** sửa format (không làm tròn 0 vòng).
- Log #7 bổ sung Bug **ticket production** (#250743) với mục **1.3** + timing **~10 phút** gen+review (BA báo) — chứng minh skill nhanh hơn sau khi rule #273987 đã vào `bug-template.md`; đồng thời ghi nhận lỗi layout 1.3 dẫn tới `insert_sheet_rows.py`.
- Auto-run (lịch chạy tự động 9h/15h) vẫn **chưa bật**, không có bằng chứng nào ở đây liên quan cơ chế đó — các log trên đều là trigger tay (`Áp dụng Q&A #{id}` / Mode B theo lệnh BA).
