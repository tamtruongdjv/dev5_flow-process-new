# Checklist trước khi giao

> **Khi đọc (MANDATORY):** ngay trước khi báo hoàn thành spec. Tick đủ rồi mới xong.
> **Do NOT skip** file này dù đã quen quy tắc.

> **Nhãn: [CHECKLIST]** — Chỉ dùng để verify. Quy tắc gốc ở A–B; checklist **không** tạo chuẩn trái A–B.

Trước khi báo xong, agent còn phải: đã đọc thuật ngữ (A) + B/I; Grep regression = 0 hit (pattern trong I3af3).

Dùng trước khi giao **mọi** spec Attendance. Quy tắc đầy đủ: **Phần B** (14 quy tắc hành văn + [`writing-rules.md`](writing-rules.md) B/I).

## Đối tượng & ngôn ngữ (ưu tiên cao nhất)

- [ ] **Không** có dòng **Đối tượng đọc** trong file spec
- [ ] Dùng thuật ngữ BA thống nhất (§C + bảng Attendance Phần A): **User**, **Admin**, **request**, **setting**, **MH**, **jobtype**, **ON/OFF**… — sau khi khai báo viết tắt
- [ ] **Cấm** thuật ngữ dev: route/URL thuần kỹ thuật, API, tên field/code, container DOM, “Không ghi DB”, Pulldown (viết **danh sách chọn** / ComboBox), component, flag nội bộ
- [ ] Trong nội dung: ưu tiên **tên JP + (VN)**; mã AT00xx dùng khi cần chỉ rõ MH
- [ ] **Không** có Phụ lục kỹ thuật trong file spec
- [ ] Sơ đồ mermaid: tên nghiệp vụ / tên MH JP — không mã route

## Ý nghĩa cột / ô (mục tiêu user)

- [ ] Mỗi **cột hoặc vùng quan trọng** có dòng giải thích **Ý nghĩa** bằng tiếng Việt đời thường
- [ ] Vùng phức tạp có **tóm tắt 3–5 câu** trước bảng chi tiết
- [ ] Người đọc hiểu được: tên trên màn hình → ý nghĩa → cần làm gì

## Cấu trúc

- [ ] Header: phân loại, THÔNG TIN VỀ TÀI LIỆU (Ver)
- [ ] **Không** có THEO DÕI TÌNH TRẠNG SỬA ĐỔI trong markdown
- [ ] Mục đích + thuật ngữ (chỉ từ cần giải thích)
- [ ] Đủ section: 1.2.1, **1.2.2 Mockup**, 1.2.3; mục MSG **chỉ khi MSG > ~10** — MSG ≤ ~10 → gộp vào item (**không** tạo mục MSG)
- [ ] Cột trạng thái MSG: **Giữ nguyên MH** (không “Ở lại MH”)
- [ ] Meta tài liệu: **Người phê duyệt** — giá trị để trống
- [ ] Mục tùy chọn sau 1.2.3 (MSG / Default dài / Pass-Fail): **đánh số liên tục**, không nhảy số khi bỏ mục
- [ ] Default dài: **chỉ bảng**, không prose phía trên; Pass-Fail job chỉ khi cần
- [ ] In đậm điểm cần nổi bật (quyền, ON/OFF, ngưỡng, tên MH/button quan trọng) — không bôi cả câu
- [ ] Không nhắc Google Docs / SRS / comment review trong file spec
- [ ] Không khai báo abbr generic Admin / User; đường dẫn dùng **menu của Admin**; quyền viết **Admin có quyền FP12 All**
- [ ] Không dùng `As-is`/`as-is` — viết **Theo hiện trạng**; `nhãn` → **textlabel**; `tỷ lệ chuyên cần` → **tỷ lệ đi làm**; ngày Check-in → **ngày đi làm** (không “ngày working” trần); không jargon FE (`component`, `page-head`, `Nhóm control`, `dirty` / `form dirty` → **có thay đổi chưa lưu**, `dual-list` / `panel` → **hai danh sách chọn member** / **danh sách bên trái·phải**)
- [ ] Mô tả UI **trên → dưới, trái → phải**
- [ ] Nhiều chế độ (loại đơn, tab…) → mô tả **từng chế độ**

## Bảng item (1.2.3)

- [ ] HTML 7 cột: `# | Tên trên màn hình | Ý nghĩa | Type | Bắt buộc | Default | Description`
- [ ] **Một bảng HTML duy nhất** cho 1.2.3 (vùng A/B/C/D gộp bằng `colspan="7"`) — **cấm** tách nhiều `<table>` theo từng vùng
- [ ] Bảng HTML (1.2.1 / 1.2.3 / 1.2.4 / §2): `border="1" cellpadding="6"` + `<colgroup>` — Preview hiện lưới, không giống văn bản (I3ag4)
- [ ] **Không có dòng trống** bên trong `<table>...</table>` — kể cả trước dòng `Option:` (I3ag6)
- [ ] Description có **Mục đích / Hiển thị / Nghiệp vụ** (+ **Validate chỉ khi có** — **cấm** `Validate: N/A`; + Ảnh hưởng khi có), tách `<br><br>`; `colspan="7"` cho tiêu đề nhóm
- [ ] **Danh sách chọn:** liệt kê đủ lựa chọn, default, khi nào không chọn được, đổi thì ảnh hưởng gì
- [ ] **Checkbox / radio:** ON/OFF ban đầu, khi nào Disable, đổi thì phần nào thay đổi
- [ ] **Default** cụ thể: **OFF** / **ON** / giá trị rõ — **không** “Theo dòng”, “theo hệ thống”
- [ ] **Không** lặp giá trị Default trong Description (trừ ngoại lệ master — ghi một lần tại item đại diện)

## Quy tắc B/I (áp dụng mọi spec)

- [ ] Đường dẫn menu đúng luồng user (không tab trung gian thừa); **chỉ tới MH đang viết** (không back / giữ search trong dòng Đường dẫn)
- [ ] Quyền: AM / RE tách bullet; không “Admin xanh”
- [ ] Không section “Logic nghiệp vụ bổ sung” riêng — ảnh hưởng chéo gộp vào item
- [ ] Mockup trong `docs/specs/assets/{screen}/`; nhóm header → bảng → popup; file ảnh phụ `_05a`/`_05b` nếu có (không gọi “biến thể MH”)
- [ ] Chỉ spec item **có trên màn hình**
- [ ] Màn theo tháng: lưu = tháng hiện tại + tương lai; tháng sớm nhất = ngôn ngữ nghiệp vụ (không tên biến code)
- [ ] Popup con chỉ lưu trong popup; **保存** mới lưu bảng chính
- [ ] **jobtype**, **đồng thời thỏa mãn**, **tháng đích**, **tại setting đó**
- [ ] Không thuật ngữ dev (container ID, “Không ghi DB”, API/field); không từ Anh lạ (inclusive / suffix / **trần** / số bán góc) — dùng **tối đa / tối thiểu**
- [ ] Danh sách option: bullet + sub-bullet — không nối `/`
- [ ] Gộp control liên quan một dòng (VD ‹ / ›)
- [ ] Mọi JP trong câu có `(VN)`; Validate: MSG ngắn tại chỗ, MSG dài chỉ link 1.2.4 |

## Khi mở màn hình (1.2.1)

- [ ] Chỉ **ai được dùng** + **giá trị ban đầu**
- [ ] Chi tiết ẩn/hiện, giới hạn → ở từng dòng 1.2.3

## Cách vào màn hình (1.1)

- [ ] Đã verify từ code — mô tả bằng **menu / phím tắt / tên màn hình**, không chỉ URL
- [ ] Có mô tả sau khi gửi/lưu thành công (thông báo, màn hình liên quan)

## Thông báo & lỗi

- [ ] Message tiếng Nhật **nguyên văn** từ `ja.json`
- [ ] Kèm **`(VN ngắn)`** (bảng 1.2.4 hoặc trong Description)
- [ ] Hộp thoại: người dùng chọn gì, hệ thống làm gì tiếp
- [ ] **Button gửi / lưu:** đối chiếu FE + `ja.json` — đủ theo option; nếu có 1.2.4 thì item **chỉ refer**
- [ ] 1.2.4: **HTML table 5 cột** (Loại / Điều kiện / Message (JP) (VN) / Trạng thái tiếp theo) — **cấm** Markdown pipe-table
- [ ] Nếu tách bảng MSG: phải **100%** so với code — cấm liệt kê thiếu

## Mockup

- [ ] Mỗi khối: **2 hàng** (ảnh + mô tả) — không hàng `| | |` trống
- [ ] Ảnh đã lưu dưới `docs/specs/assets/{screen-id}/` với mã `AT00xx_…`
- [ ] Mockup: đã xử lý đúng [`mockup-and-patterns.md`](mockup-and-patterns.md) §2.0–§2.2 — **Figma master → ảnh đính kèm** (trừ khi PA override) — **1.2.2 đã gắn ảnh** đúng vị trí (không chỉ mô tả chữ; **cấm** `\| \| \|` / “bổ sung sau” khi nguồn đã có screenshot)

## Hành văn bắt buộc (chuẩn Attendance — hay bị lặp lại)

- [ ] Tiêu đề **`#### 1.2.3 Mô tả chi tiết`** (cấm “Chi tiết từng phần”); **không** prose trước/ ngoài bảng; マニュアル / title nằm **trong** bảng
- [ ] **1.2.1** và **§2 Liên quan**: **HTML table** — cấm bullet `•` prose
- [ ] **Không** mã enum/code (`BY_REQUEST`, tên hàm…) — label UI + mô tả nghiệp vụ (terminology «Mã code → cách ghi spec»)
- [ ] 1.2.1: **Quyền trên MH** (cấm “Khả năng trên MH”)
- [ ] 1.2.4 cột cuối: **Trạng thái tiếp theo** (cấm “Hành vi tiếp”); không viết “Không hoàn tất thao tác” — dùng **Giữ nguyên MH; không cập nhật dữ liệu**
- [ ] Cùng UI hai mã MH (nếu có): chia nhánh nguồn vào + quyền rõ ràng (vd AT0049/AT0049B, AT0051/AT0051B)
- [ ] Option: mỗi option một bullet `&nbsp;&nbsp;•` (không dàn ngang `/`)
- [ ] Thuật ngữ: blank / bản ghi / loại ngày / dải ngày / Target date / Paid type / Nguồn trừ quỹ / Dayoff type / convert sang giờ / breaktime / **Tình trạng nghỉ** (không “Tình trạng quỹ nghỉ”)
- [ ] AT0026 gọi **申請種類** (+ Option liên quan); **không** nhắc phần option không dùng trên MH
- [ ] Không dùng “biến thể AT00xx”; không nhồi §3 câu hỏi đã trả lời trong bảng
- [ ] NEVER đầy đủ: đã đối chiếu [`never-landmines.md`](never-landmines.md) khi nghi ngờ |
- [ ] Default **blank** (cấm “Rỗng”); **bản ghi** (cấm “dòng” khi nói record); option mỗi cái một bullet lùi
- [ ] Hành văn đầy đủ, không cộc lốc: **Các thao tác chính**; **hiển thị toast message / error popup**; **hiển thị tối đa N dòng… phần còn lại hiển thị đầy đủ khi tải file lỗi**
- [ ] **Không** meta-câu đầu 1.2.4 (“MSG ở bảng này được dùng tại…”); MSG trong item có JP+(VN) hoặc **link 1.2.4** — **cấm** “MSG lỗi chung của hệ thống” không link
- [ ] **không thỏa mãn** / **đồng thời thỏa mãn** / **thỏa mãn điều kiện** — **cấm** “thỏa” đứng một mình
- [ ] **button** — **cấm** “nút”; **user** — **cấm** “staff”; **account lock** — **cấm** “account khóa”; **hết hiệu lực** — **cấm** “mất hiệu lực”
- [ ] Label chỉ xem: **Chỉ xem, không thể edit** — **cấm** “Chỉ đọc”
- [ ] **1.2.1** không có bảng Giá trị ban đầu; default ở cột **Default**; **1.2.2** không ghi Nguồn Figma
- [ ] Không có Validate thật → **không** ghi khối Validate
- [ ] MSG trong item: JP+(VN) đủ, hoặc **link 1.2.4**; cột Loại 1.2.4 viết hoa chữ cái đầu
- [ ] **tiêu thụ** quỹ nghỉ — **cấm** “bao phủ”
- [ ] **hiển thị** — **cấm** “Hiện” / “chỉ hiện”
- [ ] Mandatory chỉ **Yes / No / N/A** — **cấm** `Conditional`
- [ ] Bảng item HTML: `colspan="7"` + `<br><br>` giữa khối Description — **cấm** pipe-table
- [ ] **Lần sửa đổi = 1.1** — không tự tăng Ver; chỉ đổi khi BA yêu cầu theo ticket mới
- [ ] MSG: Điều kiện tiếng Việt dễ hiểu; Message = `JP (VN ngắn)`; validate trống = **bắt buộc nhập nhưng lại để trống**
- [ ] Mọi JP trong Description / Điều kiện đều có `(VN)` ngắn — **cấm** JP trần khó hiểu (trừ Item JP độc lập đã có Item name/Description)
- [ ] **Cấm** chèn khối “Cách ghi bảng MSG” vào file spec
- [ ] Thuật ngữ Attendance thống nhất (xem Phần A — Thuật ngữ Attendance): **chốt chấm công**, **workform**, **research**, **chấm công**, **ngày working (có plan inside)**, **giờ plan inside**, **ngày nghỉ** (không “ngày lấy” / “ngày nghỉ bù”), **break time** (không “nghỉ giải lao”), **ngày đi làm**, **request nghỉ** / **request đi làm ngày nghỉ**, **chưa lưu** (rời trang)
- [ ] **Grep regression = 0 hit:** `ngày lấy|nghỉ giải lao|Cách ghi bảng MSG|bắt buộc mà trống|Khóa tháng|hình thức lao động|ngày nghỉ bù|bao phủ|Conditional|nút|staff|account khóa|mất hiệu lực|Chỉ đọc` (+ `thỏa` thiếu “mãn”)

## Quy trình (1.2.4)

- [ ] Có bảng MSG/Popup (**1.2.4**) khi màn có button 申請・保存 / import và số MSG **lớn** (A2); MSG ít → đủ trong Description của button
- [ ] Item dùng MSG 1.2.4 **đã dẫn link click được** (`<a href>` / markdown link) — **cấm** chỉ chữ “xem 1.2.4”
- [ ] Khi bảng 1.2.4 có M1/M2…: mỗi hàng có `id` anchor; item Validate trỏ đúng `M#` liên quan (không gom mơ hồ nếu đã tách mã)
- [ ] **Không** mô tả bước API thuần kỹ thuật trong phần user-facing (mã lỗi nội bộ chỉ dùng để đối chiếu khi soạn, không bắt buộc hiện trong spec)

## Nội dung nghiệp vụ

- [ ] Mọi button chính có mô tả bấm vào thì chuyện gì xảy ra
- [ ] Bảng dữ liệu: giải thích **từng cột** user nhìn thấy
- [ ] Liên kết màn hình khác — tên JP/VN, không chỉ mã AT
- [ ] Không viết tắt khó hiểu kiểu “không CSV / không …” — viết đủ câu
## Validate script (bắt buộc trước khi báo xong)

- [ ] Đã chạy `python .cursor/skills/drjoy-attendance-ba/scripts/validate_spec.py docs/specs/at00xx.md` → **PASS** (0 ERROR)
- [ ] (Máy mới) Đã xem [`config.example.md`](config.example.md) nếu path workspace khác mặc định

## Agent (nội bộ — không kiểm tra trong file spec)

- [ ] Đã đọc FE + i18n (+ BE nếu rule phức tạp)
- [ ] Kết quả đọc code đã **dịch** sang ngôn ngữ user trước khi ghi file

## Update spec

- [ ] **Lần sửa đổi = 1.1** trừ khi BA đã chỉ định tăng Ver theo ticket
- [ ] Nếu spec cũ còn thuật ngữ kỹ thuật / thiếu MSG button gửi → viết lại theo checklist này + đối chiếu code

## Mẫu tham chiếu

| Ưu tiên | Nguồn | Nhãn | Dùng cho |
| ------- | ----- | ---- | -------- |
| 1 | `foundation.md` + `writing-rules.md` | [CHUẨN] | Hành văn, thuật ngữ, cấu trúc option |
| 2 | Phần A (MSG) + mã I3af* trong [`writing-rules.md`](writing-rules.md) B/I | [CHUẨN] | Inventory MSG theo option của **MH đang viết** |
| 3 | `docs/specs/` + Phụ lục F | [VÍ DỤ] | Chỉ tham khảo cách viết — không bắt buộc giống mẫu |

---


---
