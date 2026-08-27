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

---

## FC-08 — #273969 (2026-08-25): Sheet 1.REQ bị sửa tay ngoài quy trình → sync sau ghi đè mất dấu vết, không ai được cảnh báo

### Triệu chứng

- Agent báo "đã sửa xong" sau khi `validate_requirements.py` PASS + `sync_req_to_sheet.py` + `check_md_sheet_sync.py` đều xác nhận khớp.
- BA phản hồi "Tôi chưa thấy sửa" — đọc trực tiếp qua Sheets API (`get_sheet_values`) thấy Sheet **vẫn là bản cũ**.
- Sync lại lần 2 (không đổi `.md`) → khớp đúng. Vài lượt sau, kiểm tra độc lập lại phát hiện Sheet có nội dung **khác cả bản cũ lẫn bản mới** (thêm dấu `:` + 2 dòng trống chưa từng xuất hiện ở bất kỳ bản `.md` nào từng ghi trong lịch sử ticket).

### Nguyên nhân gốc

| # | Nguyên nhân | Chi tiết |
| - | ----------- | -------- |
| **1** | Investigation `1.REQ` là Sheet **dùng chung** (BA/Dev/phía Nhật đều có quyền sửa) | Ai đó sửa trực tiếp trên Sheet (vd. chỉnh layout dòng trống cho dễ đọc) giữa 2 lần agent sync — hợp lệ trên Google Sheets, nhưng phá vỡ quy ước `.md` = master |
| **2** | Không có guard đối xứng phía Sheet | `check_manual_edit()` chỉ bắt `.md` bị sửa tay (dùng ở Mode B); **không có gì tương đương** phát hiện Sheet bị sửa tay — lần sync kế tiếp âm thầm ghi đè, không log, không hỏi |
| **3** | Verify ngay-sau-khi-ghi không bắt được lỗi này | `check_md_sheet_sync.py` chạy **ngay sau** batchUpdate nên luôn khớp tại thời điểm đó (đúng, không phải false positive) — độ trễ giữa lúc verify và lúc BA/agent xem lại là cửa sổ Sheet có thể bị sửa tay mà không ai biết |

### Rule

Đã thêm guard đối xứng trong `sync_req_to_sheet.py`:
- `sheet_desc_fingerprint()` + `read_sheet_descriptions()` + `check_sheet_drift()` — fingerprint nội dung Description trên Sheet ngay sau mỗi lần sync thành công (`state["last_synced_sheet_hash"]`).
- Lần sync **sau** đọc lại Sheet, so fingerprint hiện tại với fingerprint đã lưu — khác nhau → **dừng, không ghi gì**, in cảnh báo kèm link Sheet để BA tự xem, yêu cầu chạy lại với `--ack-sheet-edit` mới ghi đè.
- Guard chạy ở **mọi lần sync** (Mode A lẫn Mode B) — không chỉ riêng `--update-col`, vì Sheet có thể bị sửa tay bất cứ lúc nào.
- Test tay: giả lập sửa `D5` trực tiếp qua Sheets API → sync lần sau exit 5, đúng cảnh báo; `--ack-sheet-edit` → ghi đè + phục hồi đúng nội dung `.md`. `run_all_tests.py` vẫn PASS cả 6 bộ test sau khi thêm guard.

**Bài học cho agent:** "check báo PASS ngay sau khi ghi" **không đồng nghĩa** "Sheet sẽ còn đúng lúc BA xem" trên file dùng chung nhiều người sửa — không chỉ tin 1 lần verify tại thời điểm ghi, mà cần cơ chế phát hiện drift **giữa các lần sync**, không phải chỉ verify tức thời.

---

## FC-09 — #276987 (2026-08-21): Payroll Hướng A viết nhầm khối Hiện tại/Update lần đầu

### Triệu chứng

- Ticket subject có `給与連携開発` (Wakayama) → đúng Hướng A theo `payroll-req-mode.md` §A.
- Lần viết đầu: REQ vẫn dựng theo khung thường (`<strong>Hiện tại:</strong>` / `<strong>Update:</strong>` + bullet dài) — sai hoàn toàn khung Hướng A (3 dòng mô tả ngắn, không Hiện tại/Update, mirror `#265139`).
- BA phải chỉnh lại thủ công theo đúng mẫu `#265139` trước khi validate PASS.

### Nguyên nhân gốc

Không tra `payroll-req-mode.md` §A trước khi viết Description — mặc định áp khung REQ thường (Nhánh A/B thông thường) cho mọi ticket Dev, quên rằng payroll Hướng A là **ngoại lệ cấu trúc** (không phải chỉ ngoại lệ nội dung).

### Rule

→ [`payroll-req-mode.md`](payroll-req-mode.md) §A — REQ Hướng A **copy y hệt** khung `#265139`, cấm khối Hiện tại/Update. `validate_requirements.py` đã có exception cho marker `<!-- Payroll nhánh: Hướng A -->` (bỏ qua check Hiện tại/Update khi thấy marker này) — nhưng agent vẫn phải **tự nhận diện Hướng A trước khi viết**, validator chỉ bắt được sau khi đã viết sai. Bằng chứng đã chạy đúng lần sau: `#276888` (2026-08-27, ticket thật) viết đúng khung Hướng A ngay từ đầu — xem `timing-log.md`.
