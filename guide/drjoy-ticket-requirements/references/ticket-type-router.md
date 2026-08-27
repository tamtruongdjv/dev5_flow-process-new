# Ticket Type Router — chọn template & cổng chất lượng

> Thay cho **validator script** (output ticket đa dạng, không quét được 1 file cố định).  
> Agent **bắt buộc** chạy router này trước khi báo xong Mode A/B.

---

## Bước 1 — Tracker（Dev vs Bug）

| Dấu hiệu | Tracker | Template chính | Output |
| -------- | ------- | -------------- | ------ |
| Feature / 開発 / 改修 / 追加 | **Dev** | `requirements-template.md` + Q&A | `requirements.md` + tab `1.REQ` + tab `2b` |
| Bug / 不具合 / 障害 | **Bug** | `bug-template.md` | Sheet `1.VN_Report` 1.1+1.2 (+ mục 2 có điều kiện) |
| Không chắc | — | Ghi `meta.md` + **confirm BA** | — |

Payroll text → thêm [`payroll-req-mode.md`](payroll-req-mode.md) (heuristic; không chắc → confirm BA).

---

## Bước 2 — Profile & flow type（Dev）

| Profile | Dấu hiệu | Flow types（có thể nhiều） |
| ------- | ------- | ------------------------- |
| **S** | 1 MH, 1 thay đổi nhỏ, có SRS | `UI-MSG-ONLY` hoặc 1 type |
| **M** | 1–2 MH, setting + request, slide rõ | `REQ-APPROVAL`, `SETTING-FLAG`, … |
| **L** | Nhiều MH, batch/export, chưa đủ SRS | Tất cả type liên quan + **code-investigation** |

Chọn type theo [`flow-type-catalog.md`](flow-type-catalog.md) §1 — ticket có thể **≥2 type** → chạy **tất cả** checklist tương ứng.

---

## Bước 3 — References bắt buộc theo nhánh

| Nhánh | Luôn đọc | Thêm khi |
| ----- | -------- | -------- |
| Mọi ticket | `terminology.md`, `writing-rules.md`, `web-mobile-mapping.md` | — |
| Dev Mode A | `impact-analysis-checklist.md`, **`req-qa-traceability.md`**, `qa-coverage-checklist.md`, `qa-template.md`, `investigation-req-sync.md`, `reference-documents.md`, **`req-structure.md`**, **`fail-cases.md`** | `code-investigation.md` nếu thiếu SRS hoặc Profile L |
| Dev Mode B | `investigation-qa-sync.md`, `investigation-req-sync.md` | REQ đã có sẵn |
| Bug | `bug-template.md` | — |
| BA lệnh Merge spec | `srs-update-flow.md` | REQ + Q&A Done |

---

## Bước 4 — Cổng chất lượng trước bàn giao（checklist thủ công）

Đánh dấu **Pass/Fail** trong chat tóm tắt. **Fail bất kỳ mục ERROR** → sửa trước khi báo xong.

### Dev — ERROR

- [ ] `requirements.md` có **một bảng HTML**（không pipe-table REQ）
- [ ] Mỗi REQ = một hàng; Description trong ô（`<br>` / `•` — không blank line trong `<td>`）
- [ ] Thuật ngữ khớp `terminology.md`（thỏa **mãn**, không 「thỏa」）
- [ ] Impact matrix đã chạy（MH × thao tác）— không chỉ màn slide nhắc
- [ ] Tab `2b`: tiếng Nhật **desu/masu**; Status **`New`** sau Mode A
- [ ] Tab **`1.REQ`**: đã sync bảng REQ + **mục 2 Reference Documents** từ `requirements.md`（[`investigation-req-sync.md`](investigation-req-sync.md), [`reference-documents.md`](reference-documents.md)）
- [ ] Tab **`1.REQ` Mode A**: **không** có cột Sheet **`Update yyyy/mm/dd`**（E = Priority; không cột Update trống）
- [ ] Số hàng REQ trên Sheet **=** số REQ trong `.md`; **không** còn hàng Description cũ thừa
- [ ] Đã xác định **Nhánh A（có draft BA）** hay **Nhánh B（ticket mới）** — [`req-structure.md`](req-structure.md) §1
- [ ] Nhánh A: số MH / khung REQ **khớp** draft BA（FC-01）
- [ ] Nhánh B: REQ gen từ impact matrix — **không** mirror blind ticket Released（FC-03）
- [ ] **Không** lặp cùng nội dung nhiều REQ / **không** tách layer UI-output-NFR cùng MH（§3.3 `req-structure.md`）
- [ ] Mỗi MH impact「Có」→ **≥1 REQ**; nhiều REQ cùng MH chỉ khi **≥2 cụm độc lập**（#273541 OK; #272614 3× AT0073 NG）
- [ ] `qa-proposed.md` có **DELTA** + bảng **Decision audit**（[`req-qa-traceability.md`](req-qa-traceability.md) §5）
- [ ] Mọi bullet REQ **chưa chốt** → dòng audit「Dev tự quyết? = Không」+ Q#; không REQ「theo Q&A #N」thiếu Q
- [ ] Q **không orphan** — mỗi Q map về DELTA / bullet REQ; Q ngoài phạm vi ticket → xóa（FC-05/06）
- [ ] Checklist A～F chỉ mục **liên quan DELTA** đã rà — checklist **không** thay Decision audit

- [ ] **BA Preview Gate:** đã gửi preview trong chat và nhận OK trước khi ghi file / sync Sheet（`SKILL.md` §BA Preview Gate）— trừ khi BA lệnh bỏ qua
- [ ] Description có `<strong>` đủ 3 chỗ: tiêu đề MH + `Hiện tại:` + `Update:` — `validate_requirements.py` **PASS** — **ngoại lệ:** payroll Hướng A (#265139 style) không cần `Hiện tại:`/`Update:`
- [ ] **Đồng bộ `.md` ↔ Sheet:** mọi thay đổi `requirements.md` đã sync tab **`1.REQ`** cùng lượt — nội dung khớp（ERROR nếu chỉ sửa một nơi）
- [ ] Sync `1.REQ` bằng **`sync_req_to_sheet.py`**（partial bold）— không MCP plain text
- [ ] Văn phong: VN dùng `(…)`; JP item dùng `「…」`/`<code>`; số viết chữ số; chấm cuối chỉ câu đủ S+V（`writing-rules.md` § Văn phong）
- [ ] **Không** sửa `docs/specs/`; **không** tạo `spec-delta-*.md`

### Dev — WARNING（báo BA nếu chưa Pass）

- [ ] Web/Mobile: đã đọc Sheet mapping live
- [ ] Q&A coverage A～E（`qa-coverage-checklist.md`）
- [ ] Backup `qa-proposed.md` đã ghi

### Bug — ERROR

- [ ] Sheet `1.VN_Report`: **1.1 + 1.2** đã điền（Mode A auto）
- [ ] Mục **2** chỉ khi căn cứ rõ「暫定対処」— không chắc → **không** bịa
- [ ] **Không** auto 3.x / 4 trừ lệnh BA

### Mode B — ERROR

- [ ] Chỉ update REQ khi Q&A **Resolved / Done**
- [ ] **Rejected** → bỏ xử lý; **New / Doing** → không đổi REQ
- [ ] Nếu REQ đổi: Sheet **`1.REQ`** đã **thêm** cột **`Update yyyy/mm/dd`**; REQ không đổi → ô **`Giữ nguyên`**; REQ đổi → gạch cũ + mới **màu xanh**（[`investigation-req-sync.md`](investigation-req-sync.md)）

---

## Bước 5 — Output chat bắt buộc

```markdown
## Ticket #{id} — {Tracker} Profile {S|M|L}
**DELTA:** {1–2 câu}
**Flow types:** …
**Decision audit:** {n} điểm → {m} Q（orphan 0）
**Cổng chất lượng:** ERROR 0 / WARNING {n}
**Files:** docs/tickets/{id}/requirements.md, qa-proposed.md
**Sheet:** Investigation tab **`1.REQ`** + tab **`2b`/`2.Q&A`**
**SRS:** không sửa（chờ lệnh Merge spec nếu cần）
```

---

## Quan hệ với GenSpec

| Việc | Skill |
| ---- | ----- |
| Phân tích ticket, REQ, Q&A | **ticket-requirements**（router này） |
| Gen / validate SRS full | **drjoy-attendance-ba** + `validate_spec.py` |
| Update SRS từng item | **srs-update-flow.md**（chỉ lệnh BA） |
