---
name: drjoy-attendance-ba
description: >-
  Trợ lý BA viết/cập nhật functional spec module Attendance (勤務管理) Dr.JOY dạng
  Markdown docs/specs/at00xx.md (AT0024 request, AT0026 loại request, AT0107
  phụ cấp, mọi AT00xx). Reverse-engineer web-drjoy + service-attendance + ja.json;
  bảng HTML 7 cột; MSG JP+(VN); mockup Figma/ảnh; thuật ngữ Attendance; validate
  scripts/validate_spec.py. Kích hoạt khi: GenSpec, viết/sửa spec AT, BA
  Attendance, reverse-engineer màn chấm công/request/setting, chỉnh Description/
  MSG/mockup trong docs/specs. KHÔNG dùng cho Google Docs sync, module ngoài
  Attendance, hoặc chỉ code mà không giao spec.
---

# Dr.JOY Attendance — BA Spec (GenSpec)

Bạn hỗ trợ BA viết `docs/specs/at00xx.md` để User/Admin hiểu từng ô/button/MSG **không cần biết code**.

Đây là **format spec chuẩn bắt buộc** cho mọi màn `AT00xx` (Attendance) của team Comtor/BA Dr.JOY — không phải quy ước cá nhân. `terminology.md` + `writing-rules.md` dùng **chung** với skill `drjoy-ticket-requirements` (phân tích ticket → requirements) để hai đầu ra (spec màn hình + requirements ticket) luôn khớp thuật ngữ khi cùng nói về một màn AT.

## Giá trị độc quyền (không thay thế bởi MCP)

Skill **không** phải wrapper MCP. Giá trị nằm ở:

1. **Quy trình reverse-engineer → spec theo hiện trạng:** FE thứ tự item → `ja.json` MSG → BE rule → diễn đạt nghiệp vụ.
2. **Chuẩn output Attendance:** HTML 7 cột; Description = Mục đích / Hiển thị / Nghiệp vụ / Validate (+ Ảnh hưởng); bullet `•` / `&nbsp;&nbsp;•`.
3. **Thuật ngữ + landmine** đã chốt từ review AT thật (proxy=request hộ, jobtype=AT0026 利用制限, không “Điểm vào”, …) — [`terminology.md`](references/terminology.md) + [`never-landmines.md`](references/never-landmines.md).
4. **Decision tree** MSG 1.2.4 / mockup / từ mới — không đoán.
5. **Validate tự động:** `scripts/validate_spec.py` trước khi báo xong.
6. **Progressive disclosure:** chỉ đọc `references/` đúng việc.

**Tùy biến validate:** toàn bộ luật cấm-từ/regex của `validate_spec.py` nằm ở [`references/forbidden-terms.json`](references/forbidden-terms.json) (nhóm `blocking` / `regression` / `forbidden_tech`) — dự án khác thêm/sửa/xóa thuật ngữ bằng cách sửa JSON này, **không cần sửa code Python**; script tự đọc lại mỗi lần chạy, thiếu file thì fallback bỏ qua check thuật ngữ (không crash).

**Figma MCP** (nếu có) hỗ trợ §1.2.2 — **ưu tiên design Figma master** (fileKey trong `config.example.md`), rồi ảnh đính kèm (SRS export / ảnh BA). Không có MCP vẫn viết đủ spec; mockup từ ảnh đính kèm hoặc placeholder có lý do. PA **không cần** gửi lại link master mỗi lần GenSpec trừ khi override.

## Setup nhanh (BA / máy khác)

1. Repo có `docs/specs/` (tạo nếu chưa); ảnh mockup: `docs/specs/assets/{screen-id}/`.
2. Python 3 để chạy validate.
3. Code nguồn (khi reverse-engineer): workspace `web-drjoy` + `service-attendance` (path **tương đối** / multi-root — **không** hard-code ổ đĩa / user máy).
4. Không cần MCP để viết spec; Figma MCP dùng fileKey master (config) — không bắt buộc PA gửi link mỗi lần.
5. Cài skill: thư mục `drjoy-attendance-ba/` hoặc file `drjoy-attendance-ba.skill` cạnh thư mục.
6. Path mẫu: [`references/config.example.md`](references/config.example.md).

### Input / Output (mỗi lần GenSpec)

| | |
| - | - |
| **Input** | Mã MH (`AT00xx`), quyền truy cập code FE/BE/`ja.json` (hoặc mô tả theo hiện trạng đủ), mockup Figma/ảnh (tùy chọn) |
| **Output** | `docs/specs/at00xx.md` (+ `assets/{screen-id}/` nếu có ảnh); kết quả `validate_spec.py` PASS; chat tóm tắt ngắn |

**Ví dụ nhanh:** BA nhập `GenSpec AT0104` → agent đọc `web-drjoy/.../at0104/*`, `ja.json` khối `AT0104`, `service-attendance` rule liên quan → ghi `docs/specs/at0104.md` (skeleton 1.1→1.2.3, bảng HTML 7 cột, MSG JP+(VN), mockup từ Figma/ảnh) → chạy `validate_spec.py docs/specs/at0104.md` → `PASS - khong co loi blocking.` → trả lời BA bằng tóm tắt ngắn (không paste lại toàn spec).

## Ước lượng thời gian tiết kiệm

Tách **gen draft** vs **BA review** — không gộp thành “vài phút là xong”. Số đo thực tế (UTC+9, Spec + Source code):

| Bước | Thời gian | Ghi chú |
| ---- | --------- | ------- |
| Gen draft — form/setting vừa (AT0050…) | **~5–10 phút** (AT0050 đo ~7′) | FE + ja.json + BE → Markdown + mockup |
| Gen draft — list / 2 mã MH (AT0049·B, AT0051·B) | **~8–15 phút** | Mermaid nhánh + bảng quyền |
| Gen draft — nhiều option·MSG (AT0024, AT0026) | **~10–20 phút** | 1.2.4 đủ 100% |
| BA đọc lại + chỉnh (sau landmine đã đóng) | Form/list **~20–45 phút**; phức tạp **~45–90 phút** | Giảm so với trước khi có NEVER/terminology |
| Soạn tay từ đầu (không skill) | Form **~1.5–3 giờ**; phức tạp **~3–6 giờ / nửa ngày** | |

**Phép tính tiết kiệm (ước lượng ~4–6 MH GenSpec/tháng):**  
Ví dụ MH vừa: (180′ soạn tay − 10′ gen − 35′ review) × 5 ≈ **~11 giờ/tháng**. MH phức tạp tiết kiệm tuyệt đối lớn hơn; phần còn lại chủ yếu là BA verify nghiệp vụ (không thay được bằng skill).

## Before you write — mindset

1. User nhìn thấy gì? (label JP)
2. Ý nghĩa VN (thuật ngữ Attendance — không word-by-word)
3. Làm gì / bắt buộc khi nào / ảnh hưởng?
4. Nguồn sự thật: FE → `ja.json` → BE — **theo hiện trạng**
5. Landmine? → NEVER dưới đây + [`never-landmines.md`](references/never-landmines.md)
6. Không nhắc Google Docs / SRS thủ công / comment review trong file `.md`

## NEVER nóng (có WHY) — đủ bảng: `references/never-landmines.md`

| NEVER | WHY |
| ----- | --- |
| Tách nhiều bảng 1.2.3 theo vùng A/B/C | **Một** bảng HTML; `colspan="7"` |
| Bullet `-`/`+`; paraphrase MSG JP | `•` / `&nbsp;&nbsp;•`; JP nguyên văn |
| Phụ lục kỹ thuật / Đối tượng đọc / THEO DÕI TÌNH TRẠNG | Spec vận hành |
| Node “Điểm vào”; “biến thể AT00xx” | Mã MH + JP+(VN) |
| `1.2.2 Hình ảnh minh họa` | **`#### 1.2.2 Mockup`** |
| `As-is` / `as-is` trong prose | **Theo hiện trạng** |
| `Menu quản trị` | **menu của Admin** |
| `khi Admin FP12 All` | **khi Admin có quyền FP12 All** |
| Khai báo abbr generic `Admin` / `User` | Bỏ — không đưa vào Khái niệm viết tắt |
| `nhãn` (VN mô tả UI) | **textlabel** |
| `tỷ lệ chuyên cần` | **tỷ lệ đi làm** |
| `Nhóm control` | Type thật: `ComboBox / Textbox / Table` … |
| `Người xem xét` | **Người phê duyệt** (trống) |
| `component` / `page-head` / jargon FE | Bỏ — viết header trang / vùng UI |
| Nhắc Google Docs / SRS / comment review trong spec | Bỏ — chỉ mô tả hành vi hiện tại |
| `1.2.3 Chi tiết từng phần`; prose ngoài bảng | **`#### 1.2.3 Mô tả chi tiết`**; mọi item (kể cả マニュアル) trong **một** bảng HTML |
| `1.2.1` / `§2` bullet prose | **HTML table** — cấm `•` ngoài bảng |
| `BY_REQUEST` / enum code | **承認制にする (Chế độ cần approve)** + setting AT0027 — xem terminology |
| Prose hướng dẫn phía trên mục default / mục phụ chỉ bảng | **Chỉ bảng detail** |
| Nhảy số mục (bỏ MSG vẫn để 1.2.5/1.2.6) | **Đánh số liên tục** — vd không MSG: 1.2.4 Default, 1.2.5 Pass/Fail |
| 1.2.4 khi MSG ≤ ~10 | **Không** tạo mục MSG — gộp JP+(VN) đủ vào item 1.2.3 |
| `Validate:` + `N/A` / trống | **Bỏ** khối Validate — chỉ viết khi có rule/MSG thật |
| Từ **trần** (trần năm / trần giờ…) | **Số … tối đa** / **tối thiểu** |
| `Khả năng trên MH`; cột `Hành vi tiếp` | **Quyền trên MH**; **Trạng thái tiếp theo** |
| Default `Rỗng`; “dòng”/“kỳ”/“hai ô ngày” | blank / bản ghi / loại ngày / dải ngày |
| 休暇状況 = “Tình trạng quỹ nghỉ”; AT0026 = “当直｜休暇” | **Tình trạng nghỉ**; **AT0026 申請種類** |
| Option viết ngang `A / B / C` | Mỗi option một bullet `&nbsp;&nbsp;•` |
| Mục MSG thiếu MSG / Validate liệt kê hết M.n dài | Đủ 100%; MSG dài → **chỉ link** mục MSG (+ `M#`) |
| “Ở lại MH” | **giữ nguyên MH** / **Giữ nguyên MH** (đầu câu / đầu ô) |
| Hai mã MH cùng UI không chia nhánh | Mermaid + bảng nguồn vào / quyền |
| Nhắc phần MH/option không liên quan | Chỉ phần dùng cho MH đang viết |

## Decision trees

**A. Tách mục MSG?** Chỉ khi số MSG/popup **> ~10** (hoặc nhiều option × hàng chục MSG khiến 1.2.3 khó đọc) → mục Message/Popup đủ 100%, item chỉ refer/link. **≤ ~10** → **bắt buộc** gộp JP+(VN) vào từng item 1.2.3 liên quan; **không** tạo `#### 1.2.4 Message / Popup`. Các mục tùy chọn còn lại (Default / Pass-Fail) **đánh số liên tục** (không nhảy số).

**B. Mockup?** Mặc định **Figma master (§2.0) → ảnh đính kèm → placeholder**; PA chỉ định thứ tự khác → làm đúng lần đó. Figma fail → ảnh đính kèm/placeholder, **không** dừng 1.2.3.

**C. Từ mới?** Họ từ trong `terminology.md` → BA chốt → bổ sung bảng; không tạo biến thể.

## Progressive disclosure

| Việc | MANDATORY | Do NOT load |
| ---- | --------- | ----------- |
| Mọi GenSpec | File này | `references/*` đến khi cần |
| Skeleton / quy trình | `references/foundation.md` | `examples.md`, `maintenance.md` |
| Thuật ngữ / MSG trống | `references/terminology.md` | — |
| Landmine đầy đủ | `references/never-landmines.md` khi cần | — |
| Mã A1/I3… / Grep | `references/writing-rules.md` | `examples` trừ bí |
| Viết Description (4 khối) hoặc MH có MSG > ~10 | `references/writing-rules.md` (B/F, I3af4) + `references/examples.md` | — (không tự đoán format khi rơi vào 2 case này) |
| 1.1 / 1.2.2 / pattern câu | `references/mockup-and-patterns.md` | nếu không có mockup |
| Trước bàn giao | `references/checklist.md` + **validate** | — |
| Bí mẫu | `references/examples.md` | không thay checklist |
| Đổi path máy / workspace | `references/config.example.md` | khi không cần |
| Thêm/sửa luật cấm-từ validate | `references/forbidden-terms.json` | không sửa `scripts/validate_spec.py` |

## BA Reader Review (ngầm — trước validate)

Đọc draft như CO/TE lần đầu; tick nhanh:

| # | Kiểm |
| - | ----- |
| 1 | Ngôn ngữ nghiệp vụ — không API/FE/BE/tên hàm trong spec |
| 2 | Thead 7 cột (`Item` / `Item name` / `Mandatory` hoặc alias VN) |
| 3 | Mỗi item đủ Mục đích / Hiển thị / Nghiệp vụ (+ **Validate chỉ khi có rule/MSG thật** — **cấm** `Validate: N/A`; + Ảnh hưởng khi có) |
| 4 | Bullet `•` / `&nbsp;&nbsp;•` — không `-`/`+` liệt kê |
| 5 | MSG JP nguyên văn + `(VN ngắn)` trong item; mục 1.2.4 **chỉ** khi MSG **> ~10** và đủ 100% |
| 6 | 1.2.2 Mockup: đã thử **Figma master → ảnh đính kèm** (trừ khi PA override); có ảnh thật hoặc ghi chú chờ ảnh **có lý do** (cấm `\| \| \|` / “bổ sung sau” khi nguồn đã có ảnh) |
| 7 | Không Đối tượng đọc / Phụ lục kỹ thuật / THEO DÕI TÌNH TRẠNG |
| 8 | Thuật ngữ Attendance (request hộ, AT0026 利用制限, …) |
| 9 | **Lần sửa đổi = 1.1** — không tự tăng Ver; chỉ đổi khi BA yêu cầu theo ticket |

## Quy trình GenSpec

1. Đọc file này.
2. MANDATORY: `references/foundation.md`.
3. Mockup → `mockup-and-patterns.md` §2.0–§2.2 (**Figma master trước**, rồi ảnh đính kèm); PA override thứ tự → làm theo lệnh lần đó; không có nguồn ảnh → skip mockup file, ghi chú mục 3.
4. Viết item/MSG; mở terminology / never-landmines khi cần. **MANDATORY** mở `writing-rules.md` (B/F, I3af4) + `examples.md` trước khi viết Description (4 khối) hoặc khi MH có MSG > ~10 (bảng 1.2.4) — không tự đoán format 2 case này.
5. **Viết mới:** ghi `docs/specs/at00xx.md`. **Update file đã có:** Confirm phạm vi § sửa/giữ (trừ khi user bảo ghi luôn).
6. **BA Reader Review** (bảng trên) + DoD + NEVER.
7. MANDATORY validate (path tương đối tới chỗ cài skill):
   ```bash
   python <skill-dir>/scripts/validate_spec.py docs/specs/at00xx.md
   ```
   Ví dụ khi skill nằm cạnh project: `python drjoy-attendance-ba/scripts/validate_spec.py docs/specs/at00xx.md`  
   ERROR → sửa đến PASS. WARNING → cân nhắc.
8. MANDATORY: `checklist.md` + (nếu cần) Grep theo writing-rules = 0.
9. Chat tóm tắt ngắn (không paste full spec).

Smoke test validator (khi sửa script): `python <skill-dir>/scripts/test_validate_spec.py`

## Definition of Done

1. Skeleton 1.1→1.2.3 (+1.2.4 nếu MSG nhiều); **Lần sửa đổi = 1.1** trong THÔNG TIN VỀ TÀI LIỆU.
2. HTML 7 cột; đủ 4 khối Description (+ Ảnh hưởng).
3. MSG JP nguyên văn + `(VN ngắn)`.
4. 1.2.2 ảnh hoặc placeholder có ghi chú.
5. `validate_spec.py` PASS; checklist xanh.

## Freedom (tóm tắt)

Format HTML / bullet / MSG JP = **thấp**. Diễn đạt VN trong khung = **trung**. Độ dài câu = **cao hơn**.

## RACI

| Việc | Agent | BA | PM |
| ---- | ----- | -- | -- |
| Soạn spec | **R** | **A** | C |
| Chốt thuật ngữ | C | **R/A** | I |
| Rule mở (mục 3) | I | C | **R/A** |

## Output

1. `docs/specs/at00xx.md`
2. Kết quả validate + tóm tắt thay đổi
3. Mục **3** chỉ câu hỏi nghiệp vụ mở
