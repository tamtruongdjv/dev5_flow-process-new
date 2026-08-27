# Writing rules — REQ & Q&A

## Thuật ngữ Attendance

**File trong skill này:** [`terminology.md`](terminology.md)（bản đồng bộ với GenSpec）.

Khi viết REQ:

1. Đọc `terminology.md` trước khi dịch / đặt cụm VN.
2. **Không** tạo biến thể mới nếu bảng đã có dòng khớp / cùng họ từ.
3. Từ mới → đề xuất theo nguyên tắc trong `terminology.md` → hỏi BA → **cập nhật cả hai** file từ điển（GenSpec + skill REQ）sau khi chốt.
4. Nếu có skill GenSpec trên máy: có thể đối chiếu thêm `never-landmines.md` của GenSpec; **không bắt buộc** khi chỉ cài skill REQ.

### 付与 / 休暇付与 (chốt BA)

| JP | VN thống nhất |
| -- | ------------- |
| **休暇付与** (đủ cụm) | **Cấp quỹ nghỉ** |
| **付与** đứng một mình（nhãn dòng / không kèm 休暇） | **付与（cấp phép）** hoặc **付与（cấp quỹ）** |
| 有休自動付与 | **Cấp quỹ tự động** |

### NEVER / DO thuật ngữ riêng cho REQ (bổ sung)

- 回収 / 未回収 / 回収済み / 「hết hiệu lực」（quỹ nghỉ / Job047）→ **失効** / **未失効** / **失効済** / **Thu hồi**（xem `terminology.md`）
- 「thỏa」 → **thỏa mãn**（vd. thỏa mãn filter / thỏa mãn điều kiện — không viết「thỏa」đứng một mình）
- **lựa chọn**（khi nói pulldown / option UI）→ **option**（vd. `2 option:` — không `Hai option:` / `Hai lựa chọn:`）
- 「cải sửa」 → **sửa đổi** / **thay đổi** / **Update**
- 「standard/facility」 → **Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện**
- Giữa câu: **export** (không **Export** trừ đầu câu / tiêu đề)
- **Viết hoa từ mượn tiếng Anh giữa câu（chốt BA 2026-08-07, sửa lại 2026-08-14）:** loại chung（report, release, option, user, data, download, export, **workform**…）→ viết **thường** giữa câu, chỉ hoa đầu câu/tiêu đề. `workform` đã **bỏ** khỏi danh sách ngoại lệ viết hoa (đảo ngược chốt 2026-08-07 — trước đó ghi nhầm là tên riêng luôn viết hoa). Ngoại lệ còn lại — chỉ các thuật ngữ ghép cụm riêng sau **luôn viết hoa** dù ở giữa câu: **Dayoff Report**, **Work Report**, **Excel**. Vd. đúng: `tạo report`, `2 option`, `đã release`, `雇用形態 (workform)`, `勤務管理簿 (Work Report)`.
- **mã** (khi nói 職員コード) → **code**
- Label / tên MH / option có JP: **JP trước** + `（VN）` sau
- **Trích JP có điều kiện — chỉ khi item đó THẬT SỰ hiển thị trên đúng màn hình đang mô tả** (chốt BA 2026-08-26, #269855): trước khi viết `<code>JP</code>（VN）`, tự hỏi "cụm JP này có xuất hiện làm text/label thật trên MH đang nói tới không?". **Có** → giữ JP + gloss VN ngắn như bình thường. **Không** (vd. field đó không có title/label trên mobile dù bản PC có, hoặc đang mô tả khái niệm nghiệp vụ chứ không phải 1 UI element cụ thể) → **chỉ viết VN**, không chua JP — chua JP cho thứ không hiển thị khiến người đọc tưởng nhầm đó là text thật trên màn hình. Ví dụ sai: `trong bảng 休暇残数` khi mô tả bảng trên Mobile — Mobile **không có title** này (khác PC); đúng: `trong bảng quỹ còn lại`. Cùng REQ nếu 1 màn khác (PC) có title đó thật thì viết `休暇残数 (quỹ còn lại)` bình thường ở phần mô tả PC — không áp dụng ngược cho phần Mobile chỉ vì cùng 1 REQ.
- **Không dịch VN cho nội dung DÀI** (message lỗi, text tooltip, text popup nguyên câu) — chỉ giữ nguyên JP trong `<code>`, không thêm `（VN...）` phía sau. Gloss `（VN ngắn）` chỉ dành cho **tên/label ngắn** (tên field, tên tab, tên nút…); một câu tooltip/message đầy đủ thì Dev/TE đọc thẳng JP để implement, dịch thêm chỉ làm dài REQ không cần thiết. Ví dụ: giữ `<code>「申請中」の日数は、承認後に残日数へ反映されます。</code>` — **không** thêm `(VN: ...)` phía sau.
- **Tiêu đề REQ**（dòng `<strong>` đầu Description）: **`AT00xx` + tên chức năng**（vd. `AT0029 休暇履歴（lịch sử nghỉ）`）— **không** ghi thêm tên option/pulldown mới（対象月区分, 出力単位, CSV…）vào tiêu đề; chi tiết option nằm trong **Update**
- **日跨ぎ / request qua ngày** → **xuyên ngày**（không dùng「qua ngày」）
- **該当日** → **Target date**（không「ngày áp dụng / ngày nghỉ / ngày tương ứng」）
- Không jargon kỹ thuật / code / API / tên class / “baseline” / “PR” trong Description giao VN
- Không note meta（“đúng memo sheet”, “refer …”, “Đợt Nov（BA）”）trong Description — ghi `meta.md` / `qa-proposed.md`
- Nhiều option / ý nhỏ: **mỗi ý một bullet** (`•` / `&nbsp;&nbsp;•`), không liệt kê bằng `/` `,` `;` trên một dòng
- “Không tìm được trong lịch sử”: viết rõ trường hợp nghiệp vụ（chưa có bản ghi lịch sử / code trống trong khoảng đang chọn）→ dùng code hiện tại（mới nhất）

---

## REQ

### NEVER

- Bullet `-` / `+` / `・` → dùng `•`
- Blank line / MD block trong `<td>` → HTML `<br>` / `<strong>` / `&nbsp;&nbsp;•`
- Status `Draft` → `In Progress`
- Bịa rule → Q&A
- Paraphrase MSG JP
- REQ riêng chỉ-scope NFR
- Gen khối `## BA-ONLY` trong `requirements.md`（chốt BA 2026-08-21 — ghi chú BA → `meta.md` / `qa-proposed.md`）
- **Meta nguồn spec trong Description REQ / câu Q&A gửi KH:** không viết「theo SRS」「SRS màn hình」「§1.2.x」「đọc spec」— mô tả **hiện trạng / thay đổi** như sự thật nghiệp vụ; trace nguồn chỉ trong `qa-proposed.md` / `meta.md`（agent nội bộ）
- **Không trích dẫn ticket khác làm căn cứ cho 1 fact/quyết định trong bullet Hiện tại/Update（chốt BA 2026-08-15）:** vd. không viết `... — theo đúng convention đã áp dụng ở ticket #218479`; chỉ nêu thẳng fact (`tên sheet = ...`), không kèm mệnh đề nguồn gốc "đã áp dụng khi/theo ticket #...". Trace ticket nguồn để trong `qa-proposed.md` (mục Trace / Reference Documents). **Ngoại lệ duy nhất** — bullet `(Tham khảo — đã Release, ticket này không sửa)` dành riêng để giới thiệu 1 màn/option khác đã Release (writing-rules §Cấu trúc bullet Hiện tại/Update) **vẫn được** ghi số ticket, vì cả bullet đó chính là lời giới thiệu, không phải phụ chú gắn thêm vào 1 fact khác. Câu hỏi Q&A gửi khách thì **được** trích ticket làm căn cứ đề xuất (khác REQ Description — Q&A cần giải thích lý do đề xuất cho khách hiểu)

### DO

- Một bảng HTML; Description rộng (`colgroup` ~58%)
- **Format skill（`.md`）:** luôn **bullet** `•` / `&nbsp;&nbsp;•` trong **Hiện tại** / **Update** — **không** bắt chước layout prose Investigation（vd. 「Bên dưới filter X, thêm…」）; giữ skeleton đã chốt trong `requirements-template.md`
- Hiện tại / Update trong ô Description — văn phong **non-tech**, đủ để VN code/test
- **Tiêu đề**（dòng `<strong>` đầu）: `AT00xx` + tên chức năng（vd. `AT0029 休暇履歴（lịch sử nghỉ）`）— **không** ghi tên option/pulldown mới vào tiêu đề
- **1 REQ ảnh hưởng nhiều màn（chốt BA 2026-08-17）:** mỗi màn **một dòng `<strong>` riêng**（liệt kê liên tiếp trước `Hiện tại:`）— **không** gộp nhiều mã màn bằng dấu phẩy trên cùng 1 dòng. Mỗi dòng vẫn đủ mã màn + tên JP + `（VN）`／English gloss. Vd. đúng:<br>`<strong>AT0001 出勤簿 (Work Report)</strong><br><strong>AT0000 TOP 出勤簿 (Work Report, bản gọn)</strong><br><br><strong>Hiện tại:</strong>`<br>Sai: `<strong>AT0001, AT0000 出勤簿 (Work Report)</strong>`. **Máy kiểm:** `validate_requirements.py` chặn ERROR khi 1 dòng `<strong>` tiêu đề có 2 mã màn nối bằng dấu phẩy.
- **Tách REQ:** canonical [`req-structure.md`](req-structure.md). **Mặc định:** mỗi MH impact「Có」→ **≥1 REQ**（tiêu đề `AT00xx …`）. Ví dụ 帳票: **AT0073** + **AT0029** = 2 REQ — **không** 3 REQ cùng AT0073 cho cùng 出力単位.
- **Ticket mới（không draft BA）:** gen từ impact matrix + SRS — **không** copy cấu trúc REQ ticket Released khác（FC-03）.
- **Có draft BA trên `1.REQ`:** bám **số REQ + MH** — refine only — **không** ghi đè cấu trúc（FC-01）.
- **Nhiều REQ cùng MH — cho phép** khi **≥2 cụm thay đổi độc lập** Dev test tách được（#273541: 3 pulldown AT0029）.
- **Nhiều REQ cùng MH — cấm** khi **cùng một tính năng** tách theo layer（UI / output / NFR）hoặc **lặp nội dung** Hiện tại/Update（FC-01 / #272614）.
- Edge case（xuyên ngày, xuyên tháng, sort）→ đặt REQ **filter / output** liên quan nhất.
- Mỗi REQ **Update** có bullet: `• Phạm vi thay đổi: áp dụng cho tất cả các bệnh viện`（làm rõ phạm vi cho Dev/TE — **không** chấm cuối, đảo ngược chốt 2026-08-03, chốt lại 2026-08-12: đây là cụm, không phải câu đủ S+V）
- **Pulldown / filter mới:** trong **Update** ghi đủ — tên JP + `（VN）`, default, option; kèm **text mô tả JP** cạnh pulldown（`<code>…</code>`）lấy từ slide/Figma/design
- **Hiện tại** mô tả cột export / UI: liệt kê **đủ tên cột** nếu biết（đọc slide + code export nếu cần）— **không** gom chung「các cột ngày」khi spec cần cụ thể（vd. 該当日, 申請日, 増減日, 有効期間, ngày 失効 ở 操作｜備考）
- **Định dạng dữ liệu:** diễn giải **rõ**, không mơ hồ — vd. format không thứ → **data dạng số** để tính toán（**không phải chuỗi ký tự**）; **không** viết「số / text」chung chung
- **Thuật ngữ:** bắt buộc `terminology.md` trước khi viết — **該当日** → **Target date**; **日跨ぎ** → **xuyên ngày**; **休暇履歴** → **lịch sử nghỉ**
### Văn phong & dấu câu（chốt BA 2026-08-03）

| Rule | Chi tiết |
| ---- | -------- |
| **Ngoặc VN** | Mô tả tiếng Việt dùng **ngoặc đơn half-width** `(…)` — vd. `出力単位 (đơn vị export)`, `所属 (phòng ban)` |
| **Ngoặc kép JP** | Tên item / option / label **tiếng Nhật** dùng **`「…」`** hoặc `<code>…</code>` — **không** bọc VN bằng ngoặc kép |
| **Dấu chấm cuối bullet** | Chỉ thêm `.` khi là **câu hoàn chỉnh**（đủ chủ ngữ + vị ngữ）— bullet mảnh / cụm danh từ / dòng sau dấu `:` **không** chấm |
| **Số lượng** | Viết **chữ số**: `2 option`, `3 loại` — không `Hai option`, `Ba loại` |
| **JP + VN cùng dòng** | JP trước + `(VN)` sau — vd. `休暇履歴 (lịch sử nghỉ)` |

**Ví dụ:**

| Sai | Đúng |
| --- | ---- |
| `Hai option:` | `2 option:` |
| `…gói ZIP.`（cụm sau dấu `:`） | `…gói ZIP`（không chấm） |
| `出力単位（đơn vị xuất file）.`  ← cũ | `出力単位 (đơn vị export)` |
| `Màn AT0073 chưa có radio.`（câu đủ S+V） | Giữ dấu chấm |

### Bold Description（bắt buộc — `.md` + Sheet）

| Phần | Bold? | Cách |
| ---- | ----- | ---- |
| Tiêu đề MH `AT00xx …` | ✅ | `<strong>AT0073 …</strong>` |
| Nhãn `Hiện tại:` | ✅ | `<br><br><strong>Hiện tại:</strong><br>` |
| Nhãn `Update:` | ✅ | `<br><br><strong>Update:</strong><br>` |
| Bullet body | ❌ | Plain text |

- **`.md`:** luôn dùng `<strong>` đúng 3 chỗ — `validate_requirements.py` **PASS** trước sync.
- **Sheet `1.REQ`:** sync bằng `scripts/sync_req_to_sheet.py`（`textFormatRuns` partial bold）— **không** ghi Description bằng MCP `update_sheet_values` thuần（mất bold）.
- Cổng router: thiếu `<strong>Hiện tại:` / `Update:` → **ERROR**.

- **備考:** hành vi UI từ Q&A（giữ/reset filter, …）→ ghi **備考** sau Mode B; **không** ghi Q# / trace Q&A vào **備考** hoặc Description handoff — trace chỉ trong `meta.md` / `qa-proposed.md`. Vi phạm thật đã xảy ra (BA review 2026-08-26, #269855): agent ghi `Đã chốt design qua Q1, Q2` vào 備考 — BA sửa lại thành `Tham khảo link design` (người đọc Sheet ngoài BA không cần biết chốt qua Q# nào, chỉ cần biết còn việc phải làm gì / tham chiếu đâu)
- **Thứ tự REQ:** sort **High** trước **Normal**; đánh lại ID; ưu tiên theo [`code-investigation.md`](code-investigation.md) §5
- Mode A/B: `requirements.md` = bảng REQ + mục 2 Reference — **không** `## BA-ONLY`
- Ticket Web: tra `web-mobile-mapping.md` — ghi thêm Mobile khi cần
- Payroll: `payroll-req-mode.md`（overview mới vs REQ sửa）; Hướng A → HTML comment `<!-- Payroll nhánh: Hướng A -->`
- Có đổi SRS: ghi trong REQ; **update `docs/specs/` chỉ khi BA lệnh**（`srs-update-flow.md`）— Mode A/B **không** đè SRS, **không** tạo file delta

### Viết ngắn gọn, rõ ý（chốt BA 2026-08-21, ticket #272614）

| Rule | Chi tiết |
| ---- | -------- |
| **Mục tiêu** | REQ đủ để Dev/TE implement — **không** viết dài hơn mức cần thiết |
| **Bỏ nội dung thừa** | Không lặp ý đã nêu ở bullet/option khác (vd. text label option đã có trong `2 option:` thì **không** thêm bullet riêng dù Q&A có trả lời). Không giải thích phủ định thừa (vd. bỏ「không cố định sẵn 1 loại đuôi cho mọi trường hợp」khi câu dương「lấy đúng đuôi file theo file thật」đã đủ) |
| **Tách bullet dài** | 1 bullet nhiều câu / nhiều chi tiết → tách thành sub-bullet `&nbsp;&nbsp;•` — đặc biệt ở **Hiện tại** (case (a)/(b), quy tắc tên file/sheet) |
| **Ngoặc vuông cho format cụ thể** | Chỉ bọc **pattern tên** trong `[…]` — label đặt **ngoài**: `Tên file = [Năm_tên bệnh viện_…]`, `Tên sheet = [Employee code_họ tên]` — **không** viết `[Tên file = …]` |
| **Không dùng "convention"** | Người đọc REQ thường không hiểu — viết **tương tự Work Report（Excel）đã release** hoặc **tương tự format hiện tại** |
| **Sau Mode B / Q&A** | Chỉ ghi vào Update phần **còn thiếu so với draft** — không copy nguyên câu trả lời Q&A nếu đã được tổng hợp ở bullet khác |
| **Bullet cha có sub-bullet — không lặp ý** (chốt BA 2026-08-25, ticket #273969) | Khi các sub-bullet `&nbsp;&nbsp;•` bên dưới đã mô tả đủ chi tiết (vị trí, điều kiện, ví dụ…), bullet cha chỉ nêu **tổng quan ngắn gọn** (làm gì, ở đâu) — **không** lặp lại chi tiết đã có ở sub-bullet. Vd. sai: `Thêm 1 dòng "xóa N giờ" riêng, đặt ở cuối danh sách, ngay phía trên bản ghi thu hồi` khi sub-bullet ngay dưới đã có ví dụ nêu rõ đúng vị trí đó — đúng: `Thêm bản ghi xóa quỹ convert vào 休暇簿` rồi để chi tiết vị trí/niên độ trong sub-bullet |

Chạy thêm bộ lọc §5 `accuracy-checklist.md` trước khi báo xong: mỗi bullet phải trả lời「có cần không? đã lặp chưa? có tách đủ nhỏ chưa?」— với bullet cha có sub-bullet, hỏi thêm「câu cha có đang nói lại y hệt điều sub-bullet đã nói không?」

### Cấu trúc bullet Hiện tại / Update（chốt BA 2026-08-07）

| Rule | Chi tiết |
| ---- | -------- |
| **Thứ tự bullet Hiện tại** | Fact của **màn hình/tính năng đang sửa** đứng trước; màn hình/option **khác đã Release** chỉ dùng để tham chiếu → đẩy xuống **bullet cuối cùng**, ghi rõ `(Tham khảo — đã Release, ticket này không sửa)` |
| **Không lặp qualifier khi BA đã xác nhận chỉ còn 1 dạng** | Vd. nếu BA xác nhận màn chỉ còn Excel (không PDF) → bỏ hậu tố `(bản Excel)` lặp lại mỗi bullet, chỉ giữ nguyên tên option hiển thị trên UI |
| **Không liệt kê field/số liệu không ảnh hưởng đối ứng** | Vd. `表示件数` (số bản ghi hiển thị) chỉ đưa vào **Update** nếu nó thật sự là căn cứ cho một giới hạn (trần sheet) — không tự liệt kê ở Hiện tại như một fact riêng |
| **Không diễn giải chi tiết implementation nội bộ (escaping ký tự, v.v.)** | Chỉ giữ phần ảnh hưởng **output quan sát được** (vd. dấu nối trong tên file); bỏ chi tiết chỉ có ý nghĩa phòng lỗi kỹ thuật (vd. thay `/` bằng `_` để tránh lỗi path) |
| **`N option:` thay vì `N option giữ nguyên ý nghĩa hiện có:`** | Ghi thẳng `2 Option:` rồi liệt kê option + giải thích ý nghĩa từng option ngay dưới — không thêm cụm đệm không có ý nghĩa SPEC |
| **Ràng buộc kỹ thuật nội bộ Dev không vào REQ Description** | Vd. "FE và BE phải mở rộng whitelist đồng thời" là chuyện Dev tự biết khi implement — viết ở `qa-proposed.md` trace/decision audit, **không** viết thành bullet Update gửi khách/Dev đọc REQ |
| **Tiêu chí nghiệm thu (検収条件) đã có sẵn trong ticket gốc** | Không lặp lại nguyên văn trong REQ Description (vd. 5 mục tối ưu performance) — Test lấy trực tiếp từ ticket; REQ chỉ giữ phần ảnh hưởng UI/behavior mà user thấy được |
| **Viết hoa chữ cái đầu mỗi bullet** | Bullet Vietnamese phải viết hoa ký tự đầu — `validate_requirements.py` cảnh báo nếu bullet bắt đầu bằng chữ thường |
| **Bullet dài, nhiều hướng/nhiều đoạn con → tách bằng dòng trống (`<br><br>`)** | Khi 1 bullet Update chứa nhiều hướng (vd. Hướng A/Hướng B) hoặc nhiều đoạn con dài, chèn `<br><br>` trước đoạn đầu tiên, giữa các đoạn, và sau đoạn cuối cùng — tránh dồn thành khối chữ dài khó đọc (chốt BA 2026-08-19, ticket #273969) |

**Trước khi viết fact chưa chắc chắn (vd. tên field lấy từ đâu) — trace code kỹ, đừng đoán rồi ghi "chưa xác định được" vào Description.** Nếu code cho câu trả lời rõ ràng (như `getDisplayNameByReportType` gắn `displayName` với report type, không phải user) thì viết thẳng fact đó; chỉ để "chờ chốt Q&A" cho phần **thật sự** phụ thuộc quyết định nghiệp vụ của BA/JP.

### Liên kết Hiện tại → Update, phạm vi đối ứng, phân cấp bullet（chốt BA 2026-08-14）

| Rule | Chi tiết |
| ---- | -------- |
| **Fact Hiện tại phải dẫn thẳng đến Update, không liệt kê rời rạc** | Nếu hiện trạng phân theo điều kiện (vd. user có/không lịch sử, có/không group) và ticket đang xử lý đúng cái rẽ nhánh đó → viết Hiện tại thành **case (a)/(b) tường minh gắn với điều kiện đó**, không tách thành 2 bullet fact độc lập rồi để người đọc tự suy luận liên quan. Test nhanh: đọc xong Hiện tại, người đọc phải đoán được Update sắp hỏi/sửa gì — nếu không, phải viết lại theo case (a)/(b) |
| **`Phạm vi đối ứng` không chỉ là "áp dụng cho tất cả bệnh viện"** | Khi ticket có nhiều biến thể/loại report/loại màn hình cùng nhóm (vd. 3 loại 休暇簿), bullet `Phạm vi thay đổi` phải nêu **cả 2 chiều**: `áp dụng cho tất cả các bệnh viện` + `đối ứng cho tất cả các loại {report/feature} đang có trên màn hình` kèm liệt kê cụ thể từng loại (sub-bullet). Danh sách "Loại report đang có trên MH" thuộc **Phạm vi đối ứng**, không phải fact của mục Hiện tại |
| **Bullet giải thích riêng cho 1 option cụ thể phải lùi làm con của option đó** | Trong `N option:`, mọi ý chỉ áp dụng cho MỘT option (format tên file, cách chia sheet, cap số sheet, text label…) → thụt thêm 1 cấp `&nbsp;&nbsp;` làm con của dòng option đó — **không** để ngang hàng với `N option:` như bullet Update độc lập. Ý áp dụng chung cho cả option (vd. phạm vi loại report, giữ giá trị khi đổi 帳票種別) mới ở lại cấp cha |
| **Tổng quan trước, chi tiết sau** | Trong nhóm bullet con của 1 option: nêu **tổng quan** trước (tên file là gì, tên sheet là gì — cấp overview), rồi mới đến **chi tiết** (logic chia file/sheet, layout từng sheet, số lượng giới hạn) |
| **Cụm "dùng lại đúng như X đang chạy"** | Không tự nhiên trong spec — viết `vị trí, style, text mô tả tương tự như option X (đã release)`, hoặc `tham khảo design X` |
| **Cụm "Giữ hay đặt lại giá trị X khi Y"** | Khó hiểu — viết lại theo trình tự **điều kiện trước, kết quả sau**: `Khi [đổi Y] rồi quay lại, giá trị X có giữ nguyên hay đặt lại: …` |
| **Viết hoa sau dấu `=` trong công thức** | Công thức dạng `A = B_C_D` → chữ cái đầu ngay sau `=` phải viết hoa (vd. `Tên file = Năm_tên bệnh viện_...`) — áp dụng cùng nguyên tắc viết hoa đầu bullet |

**Máy kiểm:** 3 dòng cuối (dùng lại đúng như / Giữ hay đặt lại giá trị / viết hoa sau `=`) đã có rule trong `forbidden-terms.json`, chạy tự động qua `validate_requirements.py`. Riêng liên kết Hiện tại→Update, phạm vi đối ứng 2 chiều, và phân cấp bullet theo option là **judgment call** — không mechanize được bằng regex, phải tự rà theo bảng trên trước khi báo REQ xong.

### Bug (tracker Bug)

- Mode A chỉ auto **1.1 + 1.2**; mục **2** = BA; 3.x/4 = Dev/TE hoặc lệnh BA（`bug-template.md`）

---

## Q&A

### NEVER

- Tách `（質問）` / `（提案）`
- Đầu câu 「（質問）」/「Câu hỏi」
- `→ REQ#…`
- Gen `2a` ở Mode A
- Kính ngữ dài; jargon kỹ thuật
- Câu hỏi mở rồi tách đoạn đề xuất sau (dùng 1 khối; kiểu 1/2/3)

### DO

- Chọn đúng **1 trong 3 kiểu**: (1) đề xuất sẵn nếu dễ/hợp lý; (2) nêu hết hướng + cộng/trừ nếu phân vân; (3) hỏi trực tiếp nếu không đề xuất được
- **Mặc định thiên về kiểu (1)（chốt BA 2026-08-07）:** có 1 phương án rõ ràng hợp lý hơn hẳn（ít lựa chọn vận hành hơn, nhất quán với màn đã Release）→ **đề xuất thẳng phương án đó**, hỏi khách xác nhận đúng/sai — **không** mở thành câu hỏi liệt kê nhiều lựa chọn ngang nhau kiểu (2)/(3) nếu không thực sự phân vân
- **Số lựa chọn liệt kê khi dùng kiểu (2):** chỉ đưa phương án **thực tế khả thi**（thường 2, A/B）— không thêm phương án C "cho đủ" nếu không ai chọn trong thực tế
- **Phạm vi slide/ticket liệt kê một phần** → ưu tiên **kiểu 3**; hỏi mở rộng phần liên quan（đồng nhất, toàn vẹn）— xem `qa-coverage-checklist.md`
- **UI/pulldown mới** trên slide/Figma → vẫn gen câu **xác nhận gói design**（options + default + Figma）— xem `qa-coverage-checklist.md`
- **Export CSV / filter:** tách câu theo ma trận（filter × 出力単位 × edge case）; gồm sort khi đổi tiêu chí + bản ghi không có field lọc
- **Filter mới trên MH đa option:** hỏi **giữ / reset** filter khi đổi loại export trong màn vs rời màn — xem `qa-coverage-checklist.md` mục **E**
- Mode A: chỉ `2b` tiếng Nhật; desu/masu; ngắn; non-tech
- Production = Investigation; pilot = file tạm
- Mode B: **Resolved/Done** → update REQ; **Rejected** → bỏ xử lý; answer mơ hồ → cảnh báo BA

### Trình bày câu hỏi JP（chốt BA 2026-08-12 — bắt buộc `validate_qa.py` chạy trước khi ghi Sheet）

| Rule | Chi tiết |
| ---- | -------- |
| **Option/danh sách trong câu hỏi** | Mỗi item **xuống dòng riêng** — vd. liệt kê 3 loại report → 3 dòng `・…`, không dồn một câu dùng dấu phẩy |
| **Ngắt dòng theo câu** | Kết thúc câu（。）→ xuống dòng. Chỉ gộp chung đoạn khi các câu **bắt buộc đi cùng ý**, không tách được |
| **Thể văn cho mô tả phương án A/B** | Câu **mô tả nội dung** phương án → thể ngắn/từ điển（する／だ）được, không bắt buộc masu. Câu **hỏi chính** gửi khách（…でよいですか）→ giữ thể lịch sự (masu) |
| **Không chèn từ tiếng Anh mô tả khái niệm** | Vd. không viết `ユーザー情報（User Detail）` — khách JP không cần gloss tiếng Anh; chỉ allowlist mã màn hình（`AT\d{4}`/`AP\d{4}`）và tên sản phẩm/định dạng（Excel, PDF, ZIP, CSV, ID, URL, Figma） |
| **Không kính ngữ chồng** | Tránh `させていただけますでしょうか`, `ご確認させてください`, `ご教示いただけますと幸い` — dùng thể masu thường（…でよいですか／…を教えてください） |
| **Cột 画面ID nhiều mã（chốt BA 2026-08-17）** | ≥2 mã màn → **mỗi mã 1 dòng** trong ô（`<br>`）, **không** nối bằng dấu phẩy trên cùng 1 dòng — comma khiến Sheet cắt bớt không hiện hết mã. Vd. đúng: `AT0001<br>AT0000<br>AP9014`; sai: `AT0001, AT0000, AP9014` |
| **Đa dạng cách hỏi JP（chốt BA 2026-08-17）** | **Không** lặp cố định `でよろしいですか`／`てよいですか` cho mọi câu trong cùng ticket — luân phiên các mẫu: `という認識で合っていますか。`／`という認識で良いですか。`／`というふうに認識していますが、問題ないですか。`／`〜ていかがですか。`／`〜て問題ないですか。`（cộng thêm `でよいですか`／`でよろしいですか` khi thật sự phù hợp）. Ticket có ≥2 câu hỏi → **không** dùng cùng 1 mẫu kết cho quá nửa số câu |
| **Q&A dài → chia đoạn（chốt BA 2026-08-17）** | Câu hỏi nhiều ý（link design + mô tả nhiều mục + câu hỏi chính）→ tách 3 khối cách nhau **1 dòng trống**（`<br><br>`）: (1) trích dẫn link/danh sách màn, (2) mô tả bằng bullet `・` ngắn gọn, (3) câu hỏi chính. Áp dụng cả VN lẫn JP, giữ song song cấu trúc 2 cột |

**Máy kiểm:** `scripts/validate_qa.py {qa-proposed.md}` — đọc bảng `## Câu hỏi JP`, chặn cứng (ERROR) từ tiếng Anh ngoài allowlist và dấu phẩy nối nhiều mã màn ở cột 画面ID, cảnh báo (WARNING) ngắt dòng, kính ngữ dài, và lặp cùng 1 mẫu kết câu hỏi. Chạy **trước** khi ghi lên Sheet, không phải sau khi phát hiện lỗi.

## Cột Sheet `Update yyyy/mm/dd`（Mode B — không nhầm với nhãn `Update:` trong Description）

| Rule | Chi tiết |
| ---- | -------- |
| **Mode A** | Sheet **không** có cột Update — dù Description đã có nhãn **`Update:`** |
| **Mode B** | Chỉ khi Q Done/Rejected dẫn tới đổi REQ → **thêm** cột `Update yyyy/mm/dd` |
| REQ không đổi | Ghi **`Giữ nguyên`** trong ô cột Update |
| REQ có đổi | **Gạch bỏ** nội dung cũ + **nội dung mới màu xanh**（Google Sheets strikethrough + foregroundColor xanh） |
| Description（cột D） | Luôn là **bản đầy đủ mới nhất** sau Mode B — cột Update chỉ là delta review |

Chi tiết sync: [`investigation-req-sync.md`](investigation-req-sync.md).

## Strikethrough

- **Trong `.md`:** `~~text~~`（hiếm khi dùng — delta chính nằm trên Sheet）
- **Trên Sheet cột Update:** Google Sheets API `textFormat.strikethrough` + màu xanh cho phần mới
