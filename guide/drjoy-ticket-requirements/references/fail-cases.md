# Fail cases — Mode A/B（học từ ticket thật）

> Mục đích: agent **không lặp** lỗi đã xảy ra. Đọc trước khi gen REQ/Q&A.  
> Cấu trúc REQ đầy đủ: [`req-structure.md`](req-structure.md).

---

## FC-01 — #272614: Ghi đè draft BA + tách **cùng nội dung** 3 lần

### Triệu chứng

- Investigation `1.REQ` BA đã có **2 REQ**: AT0073 + AT0029.
- Mode A gen **3 REQ cùng AT0073**（UI / output / NFR）— **cùng một** 出力単位, lặp nội dung.
- Sheet còn hàng Description cũ vì sync không xóa surplus.

### Nguyên nhân gốc

| # | Nguyên nhân | Chi tiết |
| - | ----------- | -------- |
| **1** | Bỏ qua draft BA | Agent **đã đọc** `1.REQ` nhưng ghi đè cấu trúc tự nghĩ |
| **2** | Tách theo **layer** thay vì **cụm thay đổi** | UI / file / NFR = 1 tính năng → phải **1 REQ AT0073** + REQ AT0029 riêng |
| **3** | Nhầm「mirror #262274」= copy **số REQ** | #262274 chỉ tham chiếu **UI** — ticket #272614 có **2 MH** khác #273541-style |
| **4** | Sync không clear surplus | Hàng REQ cũ còn trên Sheet |

### Rule

→ [`req-structure.md`](req-structure.md) §1 Nhánh A, §3.3, §5.

---

## FC-02 — #272614: SRS mở nhưng Q&A thiếu câu High

### Triệu chứng

- `at0073.md` đã Grep/Read.
- Q&A chỉ default / giữ-reset — thiếu 所属履歴 / 休暇グループ × sheet granularity.

### Nguyên nhân

| # | Nguyên nhân |
| - | ----------- |
| **1** | Đọc SRS để **mirror** ticket Released — không map rule nghiệp vụ → Q&A |
| **2** | Checklist thiếu mục 帳票（đã thêm qa-coverage §2.F） |
| **3** |「Đã đọc SRS」≠「SRS đã dùng」trong `qa-proposed.md` |

### Rule

→ [`req-structure.md`](req-structure.md) §4 bước 5; [`qa-coverage-checklist.md`](qa-coverage-checklist.md) §2.F.

---

## FC-03 — Ticket mới: mirror blind ticket Released

### Triệu chứng

- Ticket **không** có draft BA; Investigation `1.REQ` trống.
- Agent copy **cấu trúc REQ + Q&A** từ ticket #262274 / #273541 dù MH / phạm vi khác.

### Rule

→ [`req-structure.md`](req-structure.md) §1 Nhánh B, §3.5 — gen từ **impact matrix + SRS**, Released chỉ cho UI copy.

---

## FC-05 — #272614: Hỏi PDF ngoài scope + thiếu ファイル名・シート名 + meta「SRS」trong REQ

### Triệu chứng

- Q&A Q2 hỏi「PDF版の休暇簿も対象にしますか」— ticket chỉ **休暇簿（Excel）**; hệ thống phạm vi ticket **không còn PDF**.
- Thiếu câu hỏi **ファイル名** / **シート名** khi thêm 1ファイルにまとめる.
- REQ Description ghi「theo SRS AT0073」— reader không cần meta nguồn.

### Nguyên nhân

| # | Nguyên nhân |
| - | ----------- |
| **1** | Mirror Q&A pattern #262274 / combo SRS cũ（`休暇簿` + Excel）— **không** grep code xác nhận loại 帳票 trong **phạm vi ticket** |
| **2** | Checklist §2.F thiếu mục **ファイル名・シート名** và **rà hiện trạng format** |
| **3** | Agent ghi trace SRS vào REQ thay vì diễn đạt hiện trạng thuần nghiệp vụ |

### Rule

→ `writing-rules.md` NEVER meta SRS trong REQ/Q&A KH; `qa-coverage-checklist.md` §2.F; `SKILL.md` NEVER 帳票.

**Nguyên nhân gốc đã tìm ra (2026-08-07):** lúc đó chỉ biết "đừng hỏi PDF ngoài scope" mà không biết **tại sao** code vẫn còn nhánh PDF (`getIsExportToPDF()`) dù nghiệp vụ đã bỏ hẳn PDF — dễ hiểu nhầm code còn nhánh = nghiệp vụ còn dùng. Đã chốt thành fact cố định: [`domain-facts.md`](domain-facts.md) §Report Output Format.

---

## FC-06 — Thiếu Decision audit → Q&A lệch REQ

### Triệu chứng

- Q&A hỏi nội dung **ngoài** thay đổi ticket（PDF）hoặc **thiếu** quyết định Dev cần（ファイル名 khi thêm export gộp file）.
- Checklist chạy **thay** trace REQ — không có bảng Decision audit trong `qa-proposed.md`.

### Nguyên nhân

Agent coi checklist A～F = đủ; **không** chạy câu hỏi gốc BA senior:「Dev implement bullet này không hỏi KH có kẹt không?」

### Rule

→ [`req-qa-traceability.md`](req-qa-traceability.md) — Lớp 1 Decision audit bắt buộc **trước** checklist.

---

## FC-07 — #273663: Đổi thuật ngữ toàn ticket bằng find & replace → sửa nhầm REQ không liên quan

### Triệu chứng

- Ticket có Mode B thật ở **REQ#7** (Q16 Resolved). BA yêu cầu đổi gloss VN của 失効/未失効/失効済 từ「hết hiệu lực」sang「thu hồi」.
- Agent chạy `replace_all` chuỗi「hết hiệu lực」→「thu hồi」trên **cả file** `requirements.md` — sửa luôn Description của **REQ#1～#6**（đã Approved 2026-07-30, không liên quan Q16）, dù BA chỉ định "đổi ở phần update thôi".
- Cột Update track-changes vì vậy hiện **cả 7 REQ** đều gạch+xanh, dù REQ#1～#6 không đổi logic gì — BA phải hỏi lại "các requirement này có thay đổi gì vậy?" mới phát hiện.

### Nguyên nhân gốc

| # | Nguyên nhân |
| - | ----------- |
| **1** | Coi "chốt thuật ngữ toàn ticket" = lệnh sửa **toàn bộ file** — trong khi Mode B chỉ cho phép sửa **bullet/REQ đang thuộc phạm vi Q&A** |
| **2** | Dùng `replace_all` (find & replace hàng loạt) thay vì sửa từng đoạn text thật sự mới viết — công cụ tiện nhưng phá vỡ ranh giới "chỉ sửa REQ liên quan" |
| **3** | Không hỏi lại BA "áp dụng cho REQ nào" trước khi chạy thay thế hàng loạt, dù đây là quyết định ảnh hưởng cả 7 REQ đã Approved |

### Rule

→ `SKILL.md` Mode B mục ⑥（cấm find & replace hàng loạt trên `requirements.md`）; đổi thuật ngữ/wording chung chỉ áp dụng cho phần chữ **mới viết** ở REQ đang Mode B, REQ khác giữ nguyên đến khi chính nó có Q&A riêng.

**Nâng cấp 2026-08-20 — từ rule văn bản → guard tự động:** rule chỉ ghi trong `SKILL.md` phụ thuộc agent tự đọc/tự nhớ ở mỗi lần chạy, không có gì chặn nếu quên. Đã thêm `detect_out_of_scope_changes()` + flag `--allow-req` bắt buộc trong `sync_req_to_sheet.py`: REQ nào Description đổi mà không được khai báo qua `--allow-req <id>` → script tự **exit 4, không ghi gì lên Sheet**. Cùng lúc thêm `has_any_change()` chặn luôn việc tạo cột Update rỗng khi không REQ nào đổi (bug phụ phát hiện lúc test guard này). Cả hai đã có unit test trong `test_update_column.py`.

---

## FC-04 — Pattern tóm tắt

| Fail | Dấu hiệu | Fix |
| ---- | -------- | --- |
| Ghi đè draft BA | Sheet đã có AT00xx + Description | Nhánh A |
| 3× cùng nội dung 1 MH | 3× AT0073 giống nhau | §3.3 — gộp |
| Thiếu MH | Impact「Có」nhưng không REQ | §3.1 — thêm REQ |
| Mirror blind | Ticket mới giống hệt REQ ticket cũ | Nhánh B |
| Hỏi PDF / format ngoài scope | Ticket chỉ Excel | FC-05 — rà code |
| Thiếu ファイル名・シート名 | 1ファイルにまとめる | Decision audit §4.2 |
| Thiếu Decision audit | Q lệch / thiếu so với REQ | FC-06 |
| Meta「theo SRS」trong REQ | Reader thấy trace nguồn | writing-rules NEVER |
| Q&A lệch ưu tiên | Default trước edge case | FC-02 |
| Sheet ≠ `.md` | Hàng thừa | Sync clear surplus |
| Find & replace hàng loạt sửa nhầm REQ khác | Đổi thuật ngữ → cả 7 REQ đổi màu dù chỉ 1 REQ có Q&A | FC-07 — chỉ sửa REQ đang Mode B |
