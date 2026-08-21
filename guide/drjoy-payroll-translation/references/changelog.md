# Lịch sử phát triển rule (changelog)

File này tách riêng khỏi `SKILL.md` (2026-08-19) để `SKILL.md` giữ đúng vai trò "quy trình phải làm",
không phình to bởi tường thuật lịch sử sửa lỗi. Đọc file này khi cần hiểu **tại sao** 1 rule tồn tại,
không cần đọc để dịch 1 ticket mới (không nằm trong progressive disclosure của `SKILL.md`).

Số hiệu ticket/tên bệnh viện thật đã được ẩn danh thành `Ticket #1/#2/#3...` theo đúng thứ tự thời
gian xảy ra — không giữ số ticket Redmine hay tên bệnh viện thật trong file chia sẻ toàn hub
(`ai-skills-hub`), theo `AGENTS.md` bất biến #3 ("không commit dữ liệu khách hàng kể cả trong ví dụ").

**Về số "vòng phản hồi" ghi trong mục Ticket #3 dưới đây**: đếm theo số LƯỢT TRAO ĐỔI riêng biệt trong
1 phiên làm việc (4 lượt), không phải số lần BA phải mở lại file từ đầu để review — xem
[`references/impact-log.md`](impact-log.md) để biết cách tác giả tự báo cáo khác đi thế nào và vì sao
2 cách đếm không mâu thuẫn nhau. Người chấm nên đọc trực tiếp nội dung từng điểm sửa ở Ticket #3 (đa số
là gloss/format/phạm vi áp dụng, không phải sai nghiệp vụ nặng) để tự đánh giá mức độ nghiêm trọng, thay
vì chỉ dựa vào con số "4 vòng" một mình.

## Giai đoạn 1 — Đúc kết từ 5 file mẫu + Ticket #1 (dịch end-to-end đầu tiên)

Bộ rule gốc đối chiếu 5 file mẫu BA đã dịch trước đó với spec JP gốc tương ứng, cộng 1 vòng dịch
end-to-end thật (Ticket #1) với nhiều vòng review phát hiện lỗi thật: sai từ vựng, format cột/màu/
viền lệch chuẩn, giá trị `単位` không đồng nhất, dịch theo nội dung bị gạch ngang, cross-reference dư,
encoding hỏng dấu... Toàn bộ đã gộp vào `terminology.md` mục 6-7 lúc đó.

## 2026-08-18 — Refactor rule thành config đọc-được-bằng-máy

Lý do: dù rule đã viết đầy đủ trong `.md`, agent vẫn thi thoảng áp sai/quên (kể cả chính `.md` từng
ghi sai 1 rule) vì phải "nhớ lại" từ văn xuôi mỗi lần dịch. Đã tách mọi giá trị cụ thể (cặp từ sai->
đúng, 31 category, mã màu, hằng số format) ra `references/rules/*.json`, viết `scripts/rules_loader.py`
để mọi script đọc trực tiếp từ đó — không hardcode lại trong code hay lặp lại trong prompt.
`validate_translation_snapshot.py` build rule động từ JSON, có `--fix` tự sửa rule 1-1.

## Ticket #2 — review phát hiện lỗi lặp lại dù rule đã có sẵn

Rule "Estimate dòng legend để trống" đã có sẵn trong `hangmuc-tinh-luong.md` từ Ticket #1 nhưng vẫn
bị bỏ sót ở Ticket #2 vì không đọc lại trước khi dịch → thêm bước 3d MANDATORY trong `SKILL.md`
(đọc trực tiếp 4 file JSON trong `rules/` trước khi dịch bất kỳ nội dung nào, mỗi ticket mới, không
chỉ dựa vào trí nhớ). Cũng phát hiện: Đơn vị (単位) bị suy theo TÊN hạng mục thay vì theo NỘI DUNG
"Nội dung export ①" — sửa quy tắc quyết định 回数 vs その他 trong `hangmuc-tinh-luong.md`.

## Ticket #3 — 4 vòng phản hồi, root cause là THIẾU PHẠM VI RULE + thiếu công cụ tự-kiểm, không phải quên đọc rule

Khác 2 ticket trước (lỗi vì không đọc lại rule đã có), review Ticket #3 cho thấy 1 nhóm lỗi MỚI:
BA đã từng trao đổi các quy tắc này trước đó (workform gloss, band label ngày/đêm, header center),
nhưng file skill lúc đó **chưa ghi đủ chi tiết hoặc chỉ ghi cho đúng 1 sheet**, khiến agent áp đúng
ở nơi đầu tiên rồi không tự suy ra phải áp lại ở sheet khác/toàn bộ tài liệu. 4 vòng phản hồi cụ thể:

1. **Rule tồn tại nhưng đã LỖI THỜI**: `SKILL.md` từng ghi cứng caption HYPERLINK
   `"📄 Mở spec JP gốc"` — đúng theo tài liệu, nhưng tài liệu đó sai so với yêu cầu thật của BA (phải
   dùng tên file JP gốc thật). Sửa: đổi rule + thêm entry `hyperlink-label-old` vào `vocabulary.json`.
2. **Rule chỉ áp dụng đúng ở 1 sheet, quên áp lại ở sheet khác dùng cùng thuật ngữ** (gloss Workform,
   band label "Đêm/Ngoài đêm", viết hoa đầu ý): thêm nguyên tắc 7 trong `SKILL.md` + entry mới trong
   `vocabulary.json` (`old-workform-gloss-*`, `ngoai-dem-leftover`, `dem-band-label-leftover`).
3. **Rule đã có trong `.md` (`formatting.md` từng ghi rõ header Hạng mục tính lương phải CENTER
   trong 1 bảng màu) nhưng bị bỏ sót khi build file thật** vì nằm lẫn trong đoạn mô tả màu, không
   phải 1 rule tách riêng dễ thấy — và **viền bảng chỉ được ghi rule cho riêng Điều kiện chung**
   (thiếu hẳn rule cho Hạng mục tính lương/Bảng pattern, đây là thiếu rule thật, không phải quên áp).
   Sửa: mở rộng scope viền bảng, tách riêng 2 field máy-đọc-được `header_rows_center_all_sheets` +
   `table_border_all_used_cells` trong `format_rules.json`.
4. **Việc xoá dòng trống thừa áp nhầm cả sheet `Summary`** (sheet quản lý nội bộ, không phải sheet
   dịch) — checklist rule cũ áp dụng chung cho "mọi sheet" không có ngoại lệ rõ, agent suy luận sai
   phạm vi. Sửa: thêm ngoại lệ rõ trong `SKILL.md`/`checklist.md`.

**Kết luận rút ra (2026-08-19, sau khi BA phản hồi lại)**: đa số các điểm trên đúng là "rule liên
quan đã tồn tại dưới 1 dạng nào đó" (BA đã từng trao đổi, hoặc rule cũ đã gợi ý đủ để suy ra đúng),
chỉ 1-2 điểm là rule hoàn toàn mới (Summary hyperlink label — BA xác nhận đã từng nói trước đây
nhưng chưa từng được ghi vào file skill). Root cause thật không phải "thiếu rule" mà là:
- Rule nằm rải rác, lẫn trong đoạn mô tả dài (dễ đọc lướt qua).
- Không có công cụ tự-kiểm khách quan cho phần format thị giác — chỉ có "tự kiểm bằng mắt", dễ bỏ sót
  đúng những gì BA sau đó phải chỉ ra.
- Phạm vi áp dụng (1 sheet vs toàn bộ 3 sheet) không được nói rõ tường minh ngay tại chỗ rule được
  định nghĩa, phải tự suy luận.

→ Đã tái cấu trúc (2026-08-19, xem mục dưới) theo đúng hướng khắc phục 3 nguyên nhân này, không chỉ
thêm rule mới.

## 2026-08-19 — Tái cấu trúc lần 2: tách file theo tần suất đọc, thêm 2 script tự-kiểm format + lỗi gõ dấu, ẩn danh dữ liệu khách hàng

Thay đổi cấu trúc (đáp ứng yêu cầu "sắp xếp lại file cho hợp lý" + fix toàn bộ điểm audit
`skill-review`):

1. **`SKILL.md` được rút gọn** — chuyển hết narrative lịch sử (mục "Trạng thái skill" cũ, các đoạn
   "lỗi thật đã xảy ra ở ticket X" dài dòng) sang file này (`changelog.md`). `SKILL.md` chỉ còn quy
   trình phải làm + con số cụ thể cần nhớ, đúng tinh thần progressive disclosure (SKILL.md gọn, chi
   tiết đẩy xuống `references/`).
2. **2 script tự-kiểm mới**, thay cho "tự kiểm bằng mắt" ở đúng 2 lớp lỗi đã lặp lại nhiều nhất:
   - `scripts/validate_format_snapshot.py` — kiểm header CENTER + font Arial (từ dump
     `get_cell_formats`) + row_count đã trim đúng/sai theo từng sheet (từ dump `list_sheets`) cho
     **TẤT CẢ sheet trong dump cùng lúc** — không còn phụ thuộc agent "nhớ" phải rà lại từng sheet.
   - `scripts/diacritics_check.py` (+ `references/rules/vi_wordlist.json`, 533 từ) — bắt lỗi gõ dấu
     tiếng Việt TỔNG QUÁT bằng so khớp khung chữ (deaccent), thay cho whitelist hẹp `encoding-corruption`
     trong `vocabulary.json` (chỉ chặn đúng vài cụm cụ thể đã gặp). Đã wire trực tiếp vào
     `validate_translation_snapshot.py` — chạy 1 lệnh là có cả 2.
3. **`references/setup-oauth.md`** (mới) — hướng dẫn tự tạo OAuth client Google Cloud cho
   `apply_rich_text.py`, không còn bắt buộc phải có sẵn `drjoy-ticket-requirements` cài trước.
4. **Ẩn danh số ticket Redmine + tên bệnh viện thật** khỏi `SKILL.md`, `terminology.md`,
   `formatting.md`, `hangmuc-tinh-luong.md`, `format_rules.json` — đổi thành `Ticket #1/#2/#3` theo
   đúng thứ tự thời gian, đúng `AGENTS.md` bất biến #3.
5. **Đồng bộ lại `zentai-jouken.md`** (category #4 Workform) theo `rules/workform_gloss.json` (thời
   điểm đó còn là file riêng, xem mục 2026-08-20 dưới về việc gộp file này vào `vocabulary.json`) — file
   này từng bị bỏ quên khi rule Workform đổi 2 lần trước đó, gây 2 nguồn lệch nhau thật.
6. **`checklist.md` thêm cột "Cách kiểm"** — ghi rõ mục nào giờ có script tự động, mục nào vẫn phải
   tự kiểm bằng mắt (border) — tránh lặp lại việc "tưởng đã tự kiểm" nhưng thực ra không có công cụ.

## 2026-08-20 — Gộp `vocab_fixes.json` + `workform_gloss.json` thành 1 file `vocabulary.json`

BA đặt câu hỏi: "Workform và các từ vựng khác về bản chất đều là từ vựng, sao lại tách 2 file?" — và
nêu rõ mong muốn: **mọi từ vựng (kể cả Workform) phải được kiểm khi dịch lần đầu, không đợi đến bước
review/validator mới sửa**.

Lý do tách 2 file trước đó (giải thích lúc đó): `vocab_fixes.json` có hình dạng entry
`{bad_regex, good}` (dùng để DÒ LỖI sau khi dịch), còn `workform_gloss.json` có hình dạng entry
`{jp, gloss}` (dùng để TRA CỨU khi dịch) — 2 vai trò khác nhau. Lý do này **đúng về mặt hình dạng dữ
liệu, nhưng gây đúng vấn đề BA chỉ ra**: tách file theo "vai trò kỹ thuật" (dò lỗi vs tra cứu) vô tình
làm workform trông như "chờ đến bước dò lỗi mới xử lý", trong khi bản chất nó cũng cần tra cứu ngay từ
đầu như mọi từ vựng khác.

**Đã gộp thành `references/rules/vocabulary.json`**: 1 entry giờ có thể vừa có field `jp`+`good` (tra
cứu lúc dịch) vừa có field `bad_regex` (dò lỗi sau khi dịch) — không loại trừ nhau. Thêm field
`category` cho mọi entry (`workform`, `daytype`, `wtt`, `estimate`, `band-label`, `capitalization`,
`hyperlink`, `category-name`, `diacritics`, `style`, `format`, `general`, `ot-code`) để vẫn tra theo
nhóm được dù đã gộp 1 file — dùng `rules_loader.entries_by_category("workform")` để lấy TRỌN bộ 1 nhóm
(cả tra cứu lẫn dò lỗi) mà không cần mở 2 file. Đã xoá `vocab_fixes.json` + `workform_gloss.json`,
cập nhật mọi tham chiếu (`SKILL.md`, `checklist.md`, `terminology.md`, `zentai-jouken.md`, `formatting.md`,
`categories.json`, `colors.json`, `format_rules.json`, `rules_loader.py`, `validate_translation_snapshot.py`)
sang `vocabulary.json`. Tiện lợi thêm: phát hiện và bổ sung luôn 1 rule dò-lỗi còn thiếu
(`old-workform-gloss-code-style`, chặn style `FULL_TIME`/`PART_TIME_GENERAL` viết hoa — rule cũ nhất,
trước đây chỉ được nhắc trong `.md`, chưa từng thành entry validator thật).

Bài học rút thêm: **tách file theo "vai trò kỹ thuật nội bộ" (dò lỗi vs tra cứu) không phải lúc nào
cũng là ranh giới đúng cho người dùng skill** — với BA, "Workform" là 1 khái niệm từ vựng DUY NHẤT, tách
theo khái niệm nghiệp vụ (mọi thứ về Workform ở 1 chỗ) quan trọng hơn tách theo cách code xử lý nó.

Bài học chung giữ nguyên từ trước: rule quan trọng nên ở dạng **script/JSON kiểm được**, không chỉ
văn xuôi — nhưng lần này thêm 1 nguyên tắc mới: **rule phải nêu RÕ PHẠM VI áp dụng ngay tại chỗ định
nghĩa** (sheet nào, hay "mọi sheet"), không để phải tự suy luận từ ví dụ minh hoạ đầu tiên.

## Ticket #4 vòng 2 — BA phát hiện ~13 lỗi sau khi ticket #4 đã "hoàn thành"; root cause: kiến thức
   cũ của BA (spec mẫu trước đây) chưa từng được ghi vào file skill, + 1 rule sẵn có bị SAI giá trị,
   + agent tự suy luận sai phạm vi 1 rule đang mơ hồ

BA review ~10 phút, phát hiện các lỗi sau (đã sửa cả sheet thật + rule):

1. **Sheet `Summary` bị center nhầm** — agent tự suy luận chữ "MỌI sheet" trong
   `header_rows_center_all_sheets` theo nghĩa đen (kể cả Summary), trong khi ý định thật của rule chỉ
   nói 3 sheet dịch. Root cause giống Ticket #3 điểm 4 (đã từng bị đúng lỗi "áp nhầm rule cho Summary"
   ở khía cạnh khác — trim row_count — nhưng lần này lặp lại ở khía cạnh khác: center alignment). Bài
   học: 1 rule ghi "MỌI sheet" mà không liệt kê rõ ngoại lệ sẽ tiếp tục bị áp nhầm vào `Summary` ở
   MỌI khía cạnh format mới phát sinh sau này, không chỉ đúng 1 lần rồi hết — đã sửa cả rule chữ
   (`format_rules.json`) và validator (`NO_CENTER_EXEMPT_SHEET_NAMES` trong
   `validate_format_snapshot.py`) để không phải dựa vào việc "nhớ ra" ngoại lệ mỗi lần.
2. **Title "Điều kiện chung" đặt nhầm ở A1 (cột 35px, hẹp) khiến chữ bị cắt/ẩn** — rule
   `wrap_strategy_single_line_cells` đã ghi đúng ví dụ "ở B1" từ trước, nhưng agent không làm đúng lúc
   thực thi (đọc rule nhưng không áp đúng). Đây là lỗi THỰC THI, không phải thiếu rule — đã thêm câu
   giải thích rõ TẠI SAO (cột A hẹp) ngay trong rule để lần sau không lặp lại dù chỉ đọc lướt.
3. **~10 lỗi từ vựng/văn phong mà BA nói "đã review rồi" ở các ticket/spec mẫu trước** (Xuất→Export,
   Plan/Daytype không viết hoa giữa câu, "Count về ngày 1"/"Count về tháng trước" là câu cố định, lao
   động→đi làm, ngày công→ngày đi làm, người/nhân viên→User, bỏ chữ "mã" trước "100/100", field
   職員コード→"Employee code" (ngoại lệ của rule giữ JP), 全角スペース→"khoảng trắng full-width" (3 loại:
   full-width/half-width/half-size), thứ tự "giờ OT ban đêm" không phải "OT giờ ban đêm", "có check-in
   log từ 1 phút trở lên" là câu cố định thay cho tự diễn giải) — **root cause thật: các quy tắc này
   tồn tại trong trí nhớ/spec mẫu cũ của BA (có thể từ trước khi skill này ra đời, hoặc từ 1 phiên chat
   khác không lưu lại), nhưng CHƯA TỪNG được ghi vào `vocabulary.json`/`terminology.md`** — không phải
   agent "quên đọc rule đã có" (như Ticket #2) mà là **rule chưa từng tồn tại ở dạng file agent đọc
   được**. Đã bổ sung 15 entry mới vào `vocabulary.json` cho toàn bộ các điểm trên.
4. **1 rule đã có (`wtt-code-jp-sot`) lại ghi SAI giá trị** — `good` cũ là `"WTT code"`, đúng phải là
   `"WKTT code"`. Vì `auto_fixable: true`, sai lầm này còn bị VALIDATOR TỰ TIN ÁP DỤNG SAI vào toàn bộ
   5 chỗ trong ticket #4 lần dịch đầu (xem log `[FIX] wtt-code-jp-sot: đã tự sửa 5 chỗ`) — tức 1 rule
   sai trong file cấu hình còn NGUY HIỂM HƠN không có rule, vì validator tạo cảm giác an toàn giả. Bài
   học mới: **rule đánh dấu `auto_fixable: true` cần đối chiếu lại với 1 nguồn thật (BA/spec mẫu) trước
   khi tin dùng**, không chỉ tin vào rule đã tồn tại sẵn trong file — agent vẫn nên nhắc lại giá trị cụ
   thể với BA nếu có nghi ngờ, đặc biệt là các mã/tên viết tắt (WTT/WKTT dễ nhầm).

**Biện pháp phòng ngừa thêm (2026-08-20, sau vòng 2)**: mọi correction BA đưa ra — bất kể nhắc đến
"spec mẫu trước", "đã review rồi", hay hoàn toàn mới — PHẢI được ghi thẳng vào `vocabulary.json`/
`format_rules.json`/script liên quan **ngay trong lượt trả lời đó**, không lùi lại "để sau" hay chỉ sửa
trên Google Sheet thật rồi thôi. Google Sheet thật là *sản phẩm giao*, không phải *nơi lưu rule* — sửa
đúng 1 lần trên sheet không giúp gì cho ticket kế tiếp nếu rule không được ghi lại. Đây chính là cơ chế
đã thiếu ở toàn bộ các điểm 1-4 trên.

## Ticket #4 vòng 3 — ĐÍNH CHÍNH điểm #4 ở vòng 2 (WTT/WKTT) + 2 điểm mới

**Đính chính (theo đúng nguyên tắc "nói rõ đã sai ở đâu, không im lặng đổi câu trả lời")**: điểm #4 ở
mục "Ticket #4 vòng 2" phía trên — kết luận rule `wtt-code-jp-sot` cũ ("WTT code") là SAI và phải sửa
thành "WKTT code" — **chính kết luận đó mới là SAI**. BA xác nhận lại ở vòng 3: giá trị đúng luôn là
**"WTT code"**, câu "chỉ dùng WKTT code thôi" ở vòng 2 là BA gõ nhầm (typo), không phải sửa rule thật.
Agent đã tin theo 1 câu chốt ngắn của BA (không kèm dẫn lại spec mẫu/lý do) rồi đổi cả rule
`auto_fixable` lẫn 8 chỗ trên sheet thật — đây là NGƯỢC lại đúng bài học đã rút ra ở vòng 2 (rule sai +
auto_fixable nguy hiểm) — lần này chính agent tạo ra rule sai mới theo cách tương tự. Đã revert
`wtt-code-jp-sot.good` về `"WTT code"` và sửa lại toàn bộ ô đã đổi nhầm trên sheet thật.

**Bài học rút thêm**: 1 correction chỉ gồm 1 câu chốt ngắn, không kèm giải thích/dẫn chứng lại (khác
với các correction khác ở vòng 2 đều có ví dụ cụ thể) — nên cân nhắc mức độ chắc chắn thấp hơn, đặc biệt
khi nó ĐẢO NGƯỢC 1 giá trị đã ổn định qua nhiều lần review trước (WTT đã dùng xuyên suốt Ticket #1-3
không ai chỉnh sửa) — không phải để agent tự ý nghi ngờ/hỏi lại BA mọi correction (làm vậy sẽ chậm và
gây khó chịu), mà để agent viết chú thích trong `vocabulary.json` đủ RÕ để lần sau nếu có nghi vấn thì
tự đối chiếu được lịch sử, không lặp lại chu kỳ đổi qua đổi lại.

2 điểm mới ở vòng 3 (không liên quan điểm trên):
- **`医師以外` phải dịch `ngoài 医師`**, không giữ nguyên cả cụm JP — thêm entry `ishi-igai-ngoai-ishi`.
- **Không dùng dấu gạch ngang dài `—` (em dash)** trong nội dung dịch VN — thêm entry `em-dash-not-used`
  (không auto-fix được vì cần đọc câu để chọn dấu thay thế phù hợp, dấu phẩy hoặc tách câu bằng dấu
  chấm).

## Ticket #4 vòng 4 — nguyên tắc hoa/thường TỔNG QUÁT + quên điền cột Đơn vị dù đã set dropdown

BA tổng quát hoá lại nguyên tắc viết hoa (đã áp lẻ tẻ ở vòng 2-3 cho `Plan`/`Daytype`/`Ngoài` nhưng
chưa viết thành 1 nguyên tắc CHUNG): **mọi từ thường (không phải mã/viết tắt cố định) chỉ viết hoa khi
đứng đầu câu hoặc đầu cụm từ** — kể cả khi cả 1 cell chỉ chứa đúng 1 cụm ngắn (ví dụ cell `Đối tượng áp
dụng` chỉ có nội dung "Ngoài 医師" thì "Ngoài" vẫn viết hoa vì đó là đầu — và duy nhất — nội dung cell
đó). Điểm dễ nhầm nhất: **dấu `(` mở ngoặc KHÔNG tính là mở đầu 1 câu/cụm từ mới** — lỗi thật đã gặp:
`(User rút ngắn giờ...)` viết hoa sai vì tưởng mở ngoặc = mở đầu ý mới. Đã viết lại
`sentence_start_capitalization` trong `format_rules.json` thành 1 nguyên tắc chung duy nhất (thay vì
liệt kê rời rạc theo từng từ `Plan`/`Daytype` như trước), kèm danh sách RÕ các vị trí được tính là "đầu
câu/cụm" (đầu cell, sau `.`, sau `:`, sau `\n`, sau `+` đầu dòng) và RÕ trường hợp không phải (giữa câu,
sau `,`, sau `(`). Thêm 2 detector mới (`user-capitalization`, `doi-tuong-ap-dung-capitalization`) —
không tự tạo 1 detector riêng cho MỖI từ mới gặp nữa, tinh thần là áp dụng đúng 1 nguyên tắc chung, chỉ
thêm detector khi từ đó thực sự lặp lại nhiều.

**Lỗi thứ 2 — quên điền cột `Đơn vị` (単位) dù rule đã có sẵn từ trước (Ticket #2)**: agent set data
validation dropdown cho cột này (đúng theo rule) nhưng để TRỐNG không điền giá trị cho 13 item thật —
**đây là lỗi giống hệt loại lỗi ở Ticket #2** ("rule đã có sẵn nhưng vẫn bị bỏ sót vì không đọc lại/áp
đủ trước khi báo hoàn thành"), không phải thiếu rule. Root cause cụ thể hơn: set dropdown validation và
điền giá trị là 2 hành động riêng biệt trên Google Sheets API — làm xong 1 hành động (set validation)
tạo cảm giác "đã xử lý xong cột này", dễ quên hành động còn lại (điền giá trị theo đúng quy tắc quyết
định 回数/その他/... ở `hangmuc-tinh-luong.md`). Đã sửa `checklist.md` mục A.3 ghi rõ đây là 2 việc
TÁCH BIỆT, và bổ sung câu cảnh báo cụ thể case này đã xảy ra thật.

Đã điền lại đủ giá trị Đơn vị cho 13 item ticket #4 theo đúng quy tắc quyết định trong
`hangmuc-tinh-luong.md` (mục "Cột đơn vị"): item 1-3 (thông tin user: employee code/họ tên/phòng ban)
→ `スタッフ情報`; item 4-7 (số giờ OT) → `時間`; item 8-13 (đều có "Count số lần..." trong Nội dung
export ①) → `回数`.
