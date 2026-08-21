# Glossary JP ⇄ VN — AT0060 Tính lương

Đúc kết từ 5 file spec mẫu bệnh viện thực tế (đã ẩn danh tên bệnh viện) đối chiếu trực tiếp với spec
JP gốc, cộng thêm nhiều vòng test end-to-end trên ticket thật (đã ẩn danh khách hàng). Cột "Ghi chú" nêu
rõ khi nào **giữ nguyên JP** thay vì dịch — phần dễ sai nhất nếu dịch máy word-by-word.

> **Nguồn sự thật cho TOÀN BỘ từ vựng (cặp sai->đúng đã từng dịch sai thật, VÀ bảng tra cứu khi dịch
> như Workform) đã chuyển sang [`rules/vocabulary.json`](rules/vocabulary.json)** — file này validator
> (`scripts/validate_translation_snapshot.py`) đọc trực tiếp qua `rules_loader.py` để chấm lỗi VÀ tự
> động sửa (`--fix`) những rule đơn giản, đồng thời agent đọc trực tiếp để TRA CỨU lúc dịch (không đợi
> validator). **Muốn sửa/thêm 1 entry từ vựng thì sửa ở `rules/vocabulary.json`**, không sửa ở đây —
> nội dung dưới đây chỉ để đọc hiểu ngữ cảnh/lý do bằng mắt, không phải nguồn dữ liệu cho script.

## 1. Khái niệm chấm công / OT nền tảng

| JP | VN dùng trong spec | Ghi chú |
|---|---|---|
| 所定時間 / 所定労働時間 | Giờ sở định | Lấy theo setting AT0007, KHÔNG dịch là "giờ quy định" |
| 時間外 / 残業 | OT / Giờ làm ngoài giờ | "OT" dùng trong tên cột ngắn, "giờ ngoài sở định" dùng trong câu mô tả |
| 深夜 / 深夜時間帯 | Giờ đêm / Ban đêm | Khung giờ theo AT0007, thường 22:00〜5:00 |
| 休憩時間 | Breaktime | Giữ tiếng Anh "breaktime", không dịch "giờ nghỉ giải lao" |
| 控除時間 | Giờ khấu trừ | Giờ bị trừ khỏi actual trước khi tính OT (đi muộn, về sớm, vắng mặt...) |
| 遅刻 | Đi muộn | |
| 早退 | Về sớm | |
| 欠勤 | Vắng mặt | KHÔNG dịch "nghỉ việc" |
| 中抜け / 外出 | Ra ngoài quay lại | |
| 有給休暇 | Nghỉ có lương | |
| 無給休暇 | Nghỉ không lương | |
| 特別休暇 (mã chứa "A"...) | Nghỉ đặc biệt | Ưu tiên coi là nghỉ đặc biệt nếu code leave reason trùng quy tắc riêng |
| 勤務予定 | Plan | Không dịch "kế hoạch làm việc" |
| 実績 | Actual | |
| 予定内 / plan inside | Plan inside | Giữ tiếng Anh, thuật ngữ hệ thống Dr.JOY |
| 予定外 / OT ngoài plan inside | OT (ngoài plan inside) | |
| 打刻 | Checkin / Check out / Chấm công | Tùy ngữ cảnh: 出勤打刻→Checkin, 退勤打刻→Check out |
| 出勤簿ログ / checking log | Check-in log | |
| 振替休日 | Nghỉ bù (lịch đỏ) | Luôn kèm chú thích "(bao gồm cả ngày nghỉ bù lịch đỏ 振替休日)" khi nói về ngày lễ theo calendar |
| 祝日 | Ngày lễ | |
| 週残業 | OT tuần | |
| 月残業 | OT tháng | |
| 60時間超え | Vượt mốc 60h / Mốc 60h | Mốc lũy kế tháng theo luật OT |
| 端数処理 | Làm tròn | |
| 予定 | Plan | KHÔNG dịch "dự kiến" |
| 実績 (khi đối lập với 予定, ngoài mục 実績=Actual ở trên) | Actual | KHÔNG dịch "thực tế check-in" |
| （空白）/ 空白 / 空欄 | Blank | KHÔNG dịch "để trống"/"(Để trống)" — luôn dùng tiếng Anh "Blank" (mid-câu dùng "blank" thường) |
| 標準 (khi trả lời category "Work Report Excel"/report option) | Common | KHÔNG dịch "Standard" — bệnh viện dùng report chuẩn chung thì ghi "Common", khớp với cách dùng ở các category khác ("dùng Excel/PDF common") |
| 明け | open | Đây là JP label của daytype `OPEN` trong Dr.JOY (ngày sau trực). KHÔNG dịch/diễn giải thêm "(ngày sau trực)" — chỉ viết "open", giữ nhất quán với các daytype khác (working, office, legal, non working) |
| 勤務種類 | WTT | Viết tắt của "Working Time Type" — KHÔNG dịch nghĩa, dùng thẳng "WTT" |
| 勤務種類コード | WTT code | Kết hợp quy tắc trên — KHÔNG dịch là "mã loại vụ"/"mã loại công việc" |
| コード / 番号 (khi là mã số/code chung, không phải WTT code) | code | KHÔNG dịch là "mã" — ví dụ "giờ request nghỉ có code \"99\"", "code \"00\"" |

## 2. Work pattern / Workform / Jobtype — GIỮ NGUYÊN JP khi liệt kê cụ thể

| JP | Khi nào giữ JP, khi nào dịch |
|---|---|
| 勤務パターン | Dịch nhãn category = "Work pattern"; giá trị cụ thể dịch ngắn: 個別設定→"Cá nhân", 変形労働制→"Chuyển đổi", 裁量労働制→"Tùy ý", フレックスタイム→"Flextime" (giữ tiếng Anh) |
| 雇用形態 / Workform | Dịch nhãn category = "Workform"; giá trị giữ JP + code hệ thống: `常勤 (FULLTIME)`, `非常勤 (PARTTIME GENERAL)`, `非常勤(パート) (PARTTIME PART)` |
| 職業 / Jobtype | Dịch nhãn = "Jobtype"; giá trị giữ JP nguyên khi liệt kê cụ thể: `医師`, `研修医`, `歯科医師`; dùng "All jobtype" nếu không giới hạn |
| 職名 / Jobtitle | Không dịch, giữ nguyên chuỗi JP (thứ tự phân cấp chức danh dùng để sort user): ví dụ `病院事業管理者 → 院長 → 副院長 → センター長 → 室長 → 部長 → 医長 → 副医長 → 医員 → 研修医` |
| 役職者フラグ | "Flag chức vụ" | User ON/OFF flag chức vụ — dùng để loại trừ quản lý khỏi OT |
| 所属 | Phòng ban | |

## 3. Đơn vị / cấu trúc dữ liệu hệ thống

| JP | VN | Ghi chú |
|---|---|---|
| 職員コード / 職員番号 / 個人番号 | Employee code | Không dịch "mã nhân viên"/"Mã cá nhân"/"personal number" — luôn dùng "Employee code" dù tên hạng mục JP viết khác nhau (職員コード, 職員番号, 個人番号...) |
| 氏名 | Tên user / Họ và tên user | |
| staffmonth | staffmonth | Giữ tiếng Anh, đơn vị dữ liệu tháng của 1 user |
| daytype | Daytype | Giữ tiếng Anh viết hoa: `WORKING`, `NON_WORKING`, `OFFICE_HOLIDAY`, `LEGAL_HOLIDAY`, `OPEN` |
| WTT code | WTT code | Mã phân loại loại plan (当直, 夜勤, 待機...), giữ nguyên "WTT code" |
| 兼業実績 | Actual subjob | Giờ làm thêm ở nơi khác được đăng ký tại AT0061 |
| テンプレート | Template | Giữ tiếng Anh |
| 月単位 (テンプレート) | Template month | |
| 日単位 (テンプレート) | Template day | |
| 帳票 | Report | |
| 給与連携 | Liên kết lương / Tính lương | Tên nghiệp vụ chính của module AT0060 |
| 給与連携項目一覧 | Hạng mục tính lương | Nhưng khi là TÊN SHEET/TEMPLATE thì giữ nguyên JP `給与連携項目一覧...` |

## 4. Mã hệ số OT (xx/100) — KHÔNG dịch, chỉ ghi chú ý nghĩa

| Mã | Ý nghĩa (diễn giải, không phải bản dịch để đưa vào tên cột) |
|---|---|
| 100/100 | OT ban ngày, trong sở định, ngày working/open |
| 125/100 | OT ban ngày, ngoài sở định, ngày working/open, chưa vượt 60h |
| 135/100 | OT ban ngày, ngày office holiday / legal holiday, chưa vượt 60h |
| 135/100（祝日） | Giống 135/100 nhưng rơi vào ngày lễ |
| 150/100 | OT ban đêm, ngoài sở định, ngày working/open, chưa vượt 60h |
| 150/100（60超過） | 125/100 hoặc 135/100 sau khi vượt mốc 60h |
| 160/100 | OT ban đêm, ngày office holiday / legal holiday, chưa vượt 60h |
| 160/100（祝日） | Giống 160/100 nhưng rơi vào ngày lễ |
| 175/100 | 150/100 hoặc 160/100 sau khi vượt mốc 60h |
| 25/100 | Actual trong plan inside vào ban đêm (song song với 100/100), hoặc OT ban đêm trong sở định |
| 35/100（祝日） | Actual trong plan inside vào ngày lễ (ban ngày) |
| 代休25 | Nghỉ thay thế, hệ số 25 |
| 夜間25 | Làm đêm, hệ số 25 |

> Một số bệnh viện đặt tên cột khác đi (ví dụ có bệnh viện dùng tên `時間外100/125/135/150/160`,
> `代休15/25` thay vì `xx/100`) — luôn map theo đúng file gốc, không suy diễn máy móc từ bảng trên.

> KHÔNG dùng cụm "hệ số OT" để gọi chung nhóm mã này (ví dụ trong câu "Phần hệ số OT: ...") — BA không
> dùng từ này trong file tính lương. Gọi trực tiếp bằng mã cụ thể hoặc cụm "xx/100" (ví dụ "Phần xx/100:
> không tính giờ khấu trừ...").

> Khi liệt kê nhiều daytype cạnh nhau trong 1 câu, dùng tiền tố **"Daytype"** + tên daytype viết
> **thường** (không viết hoa toàn bộ), dạng ngắn — KHÔNG nối trực tiếp không dấu cách (tránh viết dính
> `Ngày working/明け`), và KHÔNG thêm hậu tố dài như "holiday" khi liệt kê nhanh trong câu:
> - `working` (không phải WORKING)
> - `open` (thay cho `明け`, không giải thích thêm)
> - `office` (không viết `office holiday`)
> - `legal` (không viết `legal holiday`)
> - `non working`
>
> Viết đúng: `Daytype working / open: 125`, `Daytype office, legal: 135`, `Daytype: working, open`.

## 5. Cụm câu/format cố định hay lặp lại

| JP / cấu trúc gốc | VN dùng thống nhất |
|---|---|
| ※ (chú thích ngoại lệ) | Giữ ký hiệu `※`, không đổi thành "Chú ý:" hay bullet khác |
| 〜29分は0時間、30分〜は1時間 | "Dưới 30 phút làm tròn xuống, từ 30 phút trở lên làm tròn lên" |
| 対象：◯ / 有：◯ | Giữ ký hiệu `◯` khi copy bảng, hoặc dịch "Có" nếu viết thành câu |
| ヒアリングシート：... | KHÔNG dịch — ghi chú nội bộ hearing sheet, bỏ hẳn không đưa vào bản dịch |
| VD: / 例. / 例） | "VD:" |
| 全体条件シート | Sheet "Điều kiện chung" |
| 給与連携項目一覧シート | Sheet "Hạng mục tính lương" (khi nói chung) hoặc giữ tên sheet cụ thể |

## 6. Sửa lỗi triệt để sau review Ticket #1 (2026-08-18) — ưu tiên áp dụng, override mục 1-5 nếu xung đột

*(Bảng dưới đây đã đồng bộ 1:1 vào `rules/vocabulary.json` — đọc ở đây cho dễ, nhưng khi SỬA thì sửa ở
JSON để validator nhận được thay đổi ngay.)*

| Sai (đã dịch nhầm) | Đúng | Ghi chú |
|---|---|---|
| "Hình thức làm việc" | **"Workform"** | Không dịch nghĩa, giữ tiếng Anh |
| "Tăng ca" | **"OT"** | Không viết "tăng ca" trong câu mô tả, luôn dùng "OT" |
| "Kế hoạch" / "Giờ làm quy định" | **"Plan"** | Cả 2 cách viết đều đổi thành "Plan" |
| "Phân loại" (khi nói về daytype) | **"daytype"** | Ví dụ "Phân loại kế hoạch" (header sheet Pattern) → "daytype" |
| "Khắp thời gian" / "Khắp giờ" | **"Khung giờ"** | |
| 時間帯(所定時間に含む) | **"inside"** | Khung giờ tính trong giờ Plan/sở định |
| 時間帯(所定時間に含まない) | **"outside"** | Khung giờ tính ngoài giờ Plan/sở định |
| "không thuộc đối tượng tăng hệ số khi vượt 60h" | **"không thuộc đối tượng count mốc 60h"** | |
| "Không thể có nghỉ bù nhận, nên giống như không nghỉ bù" | **"Không thể request nghỉ bù nên coi như không nghỉ bù"** | Câu cũ sai chính tả + sai nghĩa |
| Mô tả loại hợp đồng (ví dụ "Hợp đồng đại học dài hạn, ngắn hạn", "Hợp đồng đại học trợ giảng bệnh viện") | **Bỏ hẳn, không dịch** | Spec tính lương chỉ quan tâm workform/work pattern/jobtype/điều kiện đối tượng — thông tin loại hợp đồng, trường/viện, dài hạn/ngắn hạn không liên quan đến hệ thống, gặp là bỏ qua |
| Cột "Đối tượng" khi có điều kiện chức vụ quản lý | **"Flag chức vụ ON"** (có chức danh) / **"Flag chức vụ OFF"** (không có chức danh) | KHÔNG dùng các cách diễn đạt khác như "chức danh quản lý", "người quản lý", "trừ chức danh quản lý (cờ chức danh ON)" — quy hết về đúng 1 trong 2 cụm cố định này |
| "Có sẵn (không)" (dịch cho `既存（無）` ở cột Estimate) | **"Có sẵn"** | Không thêm "(không)" |
| Tên hạng mục (cột "Tên hạng mục" sheet Hạng mục tính lương) chỉ giữ JP cho item cũ/hệ số OT | **Luôn song ngữ `{JP}\n{VN}` cho MỌI item, không chỉ item mới** | Dòng dưới dùng đúng thuật ngữ đã chuẩn hoá ở trên: `超勤時間125`→"OT 125", `夜勤時間`→"Giờ đêm", `休日勤務135`→"Đi làm ngày nghỉ 135", `休日深夜160`→"Đi làm đêm ngày nghỉ 160" |
| Category #1 (Điều kiện chung) | **"Tên bệnh viện"** | Giữ đúng, KHÔNG đổi thành "Bệnh viện" dù file mẫu cũ ghi vậy |
| Category #2 (Điều kiện chung) | Tên category = **"WorkReportExcel"** (viết liền, không space, giống style field code hệ thống) | Nội dung câu trả lời: tạm bỏ qua nếu spec đang dịch không cho đủ dữ kiện — nội dung thật đã được cập nhật riêng qua Q&A ticket, không tự suy ra từ JP gốc |
| Văn phong "Nội dung export ①" cho các item hệ số OT | Viết **1 câu duy nhất** gồm daytype + điều kiện ngày lễ + mốc 60h, **không nhắc lại mã hệ số** (vì đã có ở cột Tên hạng mục/Ghi chú), **không cross-ref** sang sheet Điều kiện chung (`※Chi tiết xem Điều kiện chung #15`) | Xem ví dụ ở `hangmuc-tinh-luong.md` mục văn phong |

## 7. Sửa lỗi tiếp sau review vòng 2 Ticket #1 (2026-08-18) — override mục 6 nếu xung đột

*(Cũng đã đồng bộ vào `rules/vocabulary.json`, riêng bảng Workform JP+gloss thì đồng bộ vào
`rules/categories.json` mục category #4 và `rules/colors.json` mục `bang_pattern_groups` — bảng
Workform ở dòng dưới đã LỖI THỜI, xem mục 9 override.)*

| Sai/chưa có | Đúng | Ghi chú |
|---|---|---|
| "WTT dạng khung giờ (inside)" | **"WTT inside"** | Ngắn gọn, bỏ phần diễn giải thêm |
| tương tự cho outside | **"WTT outside"** | |
| 項目(回数のみ記録) | **"timeless"** | Từ mới, item chỉ ghi nhận số lần (không có mốc giờ) |
| その他 (khi dịch nghĩa "loại khác", KHÔNG áp dụng cho giá trị cột `単位` vẫn giữ JP) | **"Other"** | KHÔNG dịch là "Khác". Không áp dụng cho cụm "Full-time đại học" (cụm này không chứa その他, không liên quan) |
| Giá trị Workform khi liệt kê cụ thể (category #4 Điều kiện chung, nhãn nhóm trong Bảng pattern...) | **Giữ JP + mở ngoặc thêm gloss tiếng VIỆT/EN ngắn sau** — ví dụ `常勤 (Full-time)`, `常勤（派遣） (Full-time cử/biệt phái)`, `非常勤 (Part-time)`, `その他 (Other)` | Đổi khác với rule cũ ở mục 2 (JP + code hệ thống dạng `FULL_TIME`) — rule MỚI này override, dùng gloss VN/EN ngắn thay vì code hệ thống viết hoa |
| "Giờ tăng ca" (cột B sheet Bảng pattern, khi label là loại giờ OT) | **"OT"** | |
| Daytype đứng đầu 1 cột/nhãn riêng (ví dụ cột A sheet Bảng pattern: `working`, `office`, `legal`, `open`, `non working`) | **Viết hoa chữ cái đầu**: `Working`, `Office`, `Legal`, `Open`, `Non working` | Chỉ áp dụng khi daytype là nhãn cột/tiêu đề độc lập — khi liệt kê giữa câu (ví dụ "của daytype working, open, non working") vẫn viết thường theo rule cũ ở mục 4 |

## 8. Sửa lỗi review Ticket #2 (2026-08-18)

*(Đồng bộ vào `rules/vocabulary.json`.)*

| Sai | Đúng | Ghi chú |
|---|---|---|
| 全スタッフ dịch là "Tất cả staff" | **"All users"** (viết hoa chữ A đầu câu) | Giữ tiếng Anh, không dịch nửa Việt nửa Anh |
| 空欄/空白 ở cột "Nội dung export ①" phải hỏi lại/tự suy nghĩ nghiệp vụ | **"Export blank"**, dịch ngay không cần xác nhận | Bản chất spec cột này đã là "chưa xuất dữ liệu" — máy móc 1-1, xem `hangmuc-tinh-luong.md` |
| Đơn vị (単位) suy theo TÊN hạng mục (tên có "回数" → gán 回数) | **Suy theo NỘI DUNG "Nội dung export ①" thật của dòng đó** — `Export blank`/không mô tả rõ đếm số lần/ngày → luôn `その他`; chỉ `回数` khi nội dung mô tả rõ công thức đếm | Lỗi lặp lại nhiều lần trong Ticket #2 — xem quy tắc chi tiết ở `hangmuc-tinh-luong.md` |
| Dòng legend cột Estimate (dòng 2 header, `新規（難）：...`) bị dịch/copy lại dù đã sửa từ Ticket #1 | **Luôn để TRỐNG** | Rule đã có trong `hangmuc-tinh-luong.md` từ trước nhưng vẫn bị bỏ sót khi tạo file mới — **PHẢI đọc lại `rules/vocabulary.json` + mục Estimate ở `hangmuc-tinh-luong.md` mỗi lần bắt đầu sheet mới**, không chỉ dựa vào trí nhớ từ ticket trước |

**Nguyên tắc bắt buộc (để tránh lặp lại đúng lỗi đã sửa ở ticket trước)**: trước khi bắt đầu dịch bất kỳ
sheet nào, **đọc trực tiếp `rules/vocabulary.json` bằng tool Read** (không chỉ nhớ lại từ ticket trước)
— vì mỗi ticket là 1 lần chạy mới, không có gì đảm bảo model tự nhớ đúng 100% mọi rule đã tích lũy nếu
không chủ động đọc lại. Sau khi dịch xong, chạy `validate_translation_snapshot.py --fix` là bước kiểm
tra CUỐI, không phải bước duy nhất — bước đọc rule TRƯỚC khi dịch mới là bước giảm lỗi thật.

## 9. Sửa lỗi review Ticket #3 (2026-08-19) — override mục 6/7 nếu xung đột, áp dụng cho MỌI sheet

*(Đồng bộ vào `rules/vocabulary.json` (lúc đó Workform còn ở file riêng `workform_gloss.json`, đã gộp
vào `vocabulary.json` từ 2026-08-20 — xem `changelog.md`) + `rules/format_rules.json` mục
`time_band_labels`/`sentence_start_capitalization`/`spec_link_label`.)*

**Nguyên tắc quan trọng nhất rút ra từ ticket này**: các rule dưới đây (và rule Workform ở mục 7) áp dụng
cho **TẤT CẢ sheet trong 1 file dịch** (Điều kiện chung + Hạng mục tính lương + Bảng pattern), không phải
chỉ sheet đầu tiên nơi rule được phát hiện/sửa. Lỗi thật: BA phải chỉ ra 2 lần trong cùng 1 ticket là rule
"chỉ sửa ở Điều kiện chung, quên áp lại Hạng mục tính lương + Bảng pattern".

| Sai | Đúng | Ghi chú |
|---|---|---|
| Gloss Workform kiểu cũ có gạch ngang: `常勤 (Full-time)`, `常勤（派遣） (Full-time cử/biệt phái)`, `非常勤 (Part-time)` | **Bảng gloss MỚI, không gạch ngang** — xem `rules/vocabulary.json` category `workform`: `常勤(Fulltime)`, `常勤（派遣）(Fulltime Dispatch)`, `非常勤 (Parttime General)`, `非常勤（パート）(Parttime)`, `非常勤（アルバイト）(Parttime Job)`, `その他 (Other)`, `なし (Nashi)` | Override hẳn dòng gloss Workform ở mục 7 phía trên. Áp dụng ở Điều kiện chung #4 VÀ mọi chỗ khác nhắc Workform (Hạng mục tính lương, nhãn nhóm cột Bảng pattern) |
| "Đêm" / "Ngoài đêm" (band label khung giờ) dịch nguyên như cũ | **"Ban đêm"** / **"Ban ngày"** | Áp dụng khi đây là band label khung giờ (Điều kiện chung #12, cột Nội dung export ① ở Hạng mục tính lương, cột Khung giờ ở Bảng pattern). KHÔNG áp dụng cho cụm "trực đêm" (tên ca trực, ví dụ 当直回数 → "Số lần trực đêm") — đây là tên duty, không phải band label |
| Chữ đầu 1 ý/câu viết thường sau dấu `:`, sau xuống dòng, hoặc sau `+` ở ĐẦU DÒNG khi liệt kê nhiều điều kiện cộng thêm | **Viết hoa chữ cái đầu** — ví dụ `+ giờ OT ngoài đêm...` → `+ Giờ OT ban ngày...` | Chữ nằm GIỮA câu (không phải đầu ý) vẫn viết thường, ví dụ `daytype working + daytype office` giữ nguyên vì `+` này nối trong 1 câu, không xuống dòng |
| Category #29 (Điều kiện chung, "Số lượng, tên, đối tượng template") dịch nội dung câu trả lời sang tiếng Việt (ví dụ "Giờ lương (Working)") | **Giữ nguyên JP** (tên template thật, ví dụ `給与連携（常勤）`) | Đây là tên file/tên template hệ thống dùng, không phải mô tả nghiệp vụ cần dịch |
| Label nút HYPERLINK ở `Summary!B1` dùng caption chung cố định `"📄 Mở spec JP gốc"` | **Dùng đúng tên file/tên spreadsheet JP gốc thật** | Rule cũ trong `SKILL.md` từng ghi cứng caption chung — đã sai so với yêu cầu thật của BA, đã sửa lại cả `SKILL.md` và thêm rule `hyperlink-label-old` vào `vocabulary.json` |
| Sheet dịch còn dòng trống thừa phía dưới (rowCount mặc định 1000 của Google Sheet mới) | **Trim `row_count` sát đúng vùng có data** (dùng `update_sheet_properties`) | Áp dụng cho `Điều kiện chung`, mỗi sheet Hạng mục tính lương, `Bảng pattern` — đây là rule chung đã có ở `checklist.md` mục D.24 nhưng dễ bị quên nếu không chủ động trim sau khi dịch xong. **KHÔNG áp dụng cho sheet `Summary`** — giữ nguyên rowCount mặc định, không trim (sửa lại 2026-08-19 sau khi BA chỉ ra: Summary là sheet quản lý nội bộ, có thể cần thêm dòng sau) |

## Việc còn mở

- Bổ sung case khi gặp trong ticket thực tế mà glossary này chưa cover (đặc biệt các mã WTT code cụ
  thể theo từng bệnh viện: 当直, 夜勤, 待機, 日勤当番, 医夜時間外...).
- Xác nhận có nên chốt hẳn "Flextime"/"Cá nhân"/"Chuyển đổi"/"Tùy ý" là 4 giá trị cố định của Work
  pattern, hay còn work pattern khác chưa gặp trong 5 file mẫu.
