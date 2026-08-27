---
name: drjoy-ticket-requirements
description: >-
  Phân tích ticket Redmine Dr.JOY → requirements.md + sync Sheet 1.REQ (Dev) hoặc 1.VN_Report (Bug) + Q&A 2b tiếng Nhật.
  Impact analysis 3 phase (Scope → Verify bằng code → Decision audit) tự tìm màn hình ảnh hưởng, BA không cần chỉ định service/màn hình.
  Mode A gen mới; Mode B update REQ theo Q&A đã trả lời; Case A màn hình mới → bàn giao GenSpec; Case B ticket Released → update spec.
  Kích hoạt: "Phân tích ticket Redmine #{id}", "Áp dụng Q&A #{id}", "Merge spec #{id}" / "Update spec #{id}".
  KHÔNG DoD/DEV/Test; KHÔNG tự sửa docs/specs/ ở Mode A/B; ghi đè không chắc → confirm BA;
  mọi sửa requirements.md phải sync Sheet 1.REQ cùng lượt.
---

# Dr.JOY — Ticket Requirements + Q&A

Ticket Redmine → **REQ** (`requirements.md` + Sheet `1.REQ`) + **Q&A JP** (Sheet `2b` + `qa-proposed.md`).

Lệnh tối thiểu: **`Phân tích ticket Redmine #{id}`** — không cần chỉ định màn hình hay service. Phase B tự dò từ code; BA chỉ định tay dễ thiếu/sai phạm vi.

### Input / Output (mỗi lần chạy)

| | |
| - | - |
| **Input** | Ticket Redmine `#{id}` (+ link Investigation / Sheet nếu có); quyền đọc code/spec khi Phase B cần |
| **Output (Dev)** | `docs/tickets/{id}/requirements.md`（**không** `## BA-ONLY` — chỉ §1 REQ + §2 Reference）+ `qa-proposed.md` (+ `meta.md` nếu cần ghi chú BA）; sync Sheet `1.REQ` + Q&A `2b`/`2.Q&A`; validate PASS |
| **Output (Bug)** | Sheet `1.VN_Report` (1.1+1.2, +1.3/2 khi có căn cứ) + backup `bug-report.md` — **không** gen REQ/Q&A `2b` |
| **Không output** | DoD / DEV / Test; tự sửa `docs/specs/` ở Mode A/B |

### Tiết kiệm thời gian (ước lượng — đo trên ticket thật)

| Pha | Agent (wall-clock) | BA review (touch) | Làm tay (ước lượng) |
| --- | ------------------ | ----------------- | ------------------- |
| Mode A · Profile **M** (Dev) | **~5–10 phút** | **~5–10 phút** | **~2–3 giờ** draft REQ + Q&A + sync |
| Mode A · Profile **S** (Bug) | **~3–9 phút** draft | **~10–20 phút** | **~30–60 phút** |
| Mode A · Profile **L** (Payroll Hướng A) | **~4–5 phút** | 1 vòng format | tương đương M |
| Mode B · 1 lượt Q&A | **~2–5 phút** | **~5 phút** | **~30 phút** sửa REQ tay |

**Phép tính mẫu (Profile M, steady state):** ~150 phút làm tay − ~7 phút agent − ~8 phút BA review ≈ **~135 phút/ticket Mode A**. Mode B: ~30 − ~3 − ~5 ≈ **~22 phút/lượt**.

**Tần suất:** 3–12 ticket Dev Attendance/tháng (BA xác nhận 2026-08-21) → tiết kiệm **~7–27 giờ/tháng** tùy tháng. Chi tiết + nguồn số đo: [`timing-log.md`](references/timing-log.md), [`impact-log.md`](references/impact-log.md). Bằng chứng chạy thật: [`evidence-log.md`](references/evidence-log.md).

Out of scope TG: thời gian chờ khách trả lời Q&A (ngày–tuần).

---

## Đọc file nào — routing bắt buộc

> SKILL.md là file **duy nhất luôn nạp**. Chi tiết ở `references/`. **Chỉ đọc file khớp tình huống** — không đọc cả thư mục.

**Luôn đọc trước mọi ticket (5 file):**

| File | Cho việc |
| ---- | -------- |
| [`ticket-type-router.md`](references/ticket-type-router.md) | Phân loại ticket → profile S/M/L → cổng chất lượng |
| [`impact-analysis-checklist.md`](references/impact-analysis-checklist.md) | Phase A/B/C — ma trận ảnh hưởng |
| [`accuracy-checklist.md`](references/accuracy-checklist.md) | **Bắt buộc trước khi chốt Description** |
| [`terminology.md`](references/terminology.md) | **Từ điển bắt buộc** — tra trước khi dịch |
| [`writing-rules.md`](references/writing-rules.md) | Văn phong JP + `(VN)`, bold, bullet, Q&A |

Quy tắc viết + cấm từ: `writing-rules.md` + [`forbidden-terms.json`](references/forbidden-terms.json) — chạy `validate_requirements.py` trước sync.

**Đọc thêm theo tình huống:**

| Gặp tình huống | Đọc file |
| -------------- | -------- |
| Viết Description REQ | [`req-structure.md`](references/req-structure.md) + [`requirements-template.md`](references/requirements-template.md) |
| REQ → Q&A | [`req-qa-traceability.md`](references/req-qa-traceability.md) |
| Câu hỏi JP tab `2b` | [`qa-template.md`](references/qa-template.md) |
| Rà export/filter/format | [`qa-coverage-checklist.md`](references/qa-coverage-checklist.md) |
| Màn chưa có spec | [`code-investigation.md`](references/code-investigation.md) |
| Nhiều loại luồng | [`flow-type-catalog.md`](references/flow-type-catalog.md) |
| Sync Sheet `1.REQ` / Mode B guard | [`investigation-req-sync.md`](references/investigation-req-sync.md) |
| Ghi Q&A Sheet `2b` | [`investigation-qa-sync.md`](references/investigation-qa-sync.md) |
| Tracker = Bug | [`bug-template.md`](references/bug-template.md) |
| Mobile / AP90xx | [`web-mobile-mapping.md`](references/web-mobile-mapping.md) — **trước** code-search |
| Payroll / 給与 | [`payroll-req-mode.md`](references/payroll-req-mode.md) |
| Reference documents | [`reference-documents.md`](references/reference-documents.md) |
| Report/export | [`domain-facts.md`](references/domain-facts.md) |
| Case A/B spec | [`spec-generation-flow.md`](references/spec-generation-flow.md) (+ [`srs-update-flow.md`](references/srs-update-flow.md) Case B) |
| Soát lỗi đã từng mắc | [`fail-cases.md`](references/fail-cases.md) + [`never-landmines.md`](references/never-landmines.md) |
| Trước handoff | [`checklist-handoff.md`](references/checklist-handoff.md) |
| Mẫu format | [`examples/`](references/examples/) |

**Setup / đổi máy:** [`config.example.md`](references/config.example.md). **Smoke test:** `python scripts/run_all_tests.py`.

**Do NOT load khi làm ticket:** `timing-log.md`, `impact-log.md`, `evidence-log.md` (chỉ khi audit/đo), `fail-cases.md` (chỉ trước draft nếu cần).

---

## BA Preview Gate（bắt buộc — chốt BA 2026-08-21）

Trước khi ghi/sửa artifact, agent **PHẢI** gửi **preview trong chat**; **CHỈ** ghi file / sync Sheet khi BA trả lời「OK」/「được」/「update đi」:

| Khi | Preview |
| --- | ------- |
| Mode A | Toàn bộ REQ + Q&A JP (+ Reference nếu có) |
| Mode B | Diff từng REQ (cũ → mới) + Q áp / bỏ qua |
| Sửa sau feedback BA | Đoạn sẽ sửa (cũ → mới) |

```text
① Preview chat — KHÔNG Write / KHÔNG sync
② BA comment → chỉnh preview — vẫn chưa ghi file
③ Lặp đến BA OK
④ Ghi file → validate → sync **1 lần**
```

**Cấm:** ghi file rồi nhờ BA sửa từng vòng. **Ngoại lệ:** BA lệnh「sửa thẳng / sync luôn / không cần preview」.

---

## Mode A — Phân tích ticket (mặc định)

```text
① Router → profile S/M/L, flow types
② DELTA → ticket thay đổi gì? (1–3 câu)
③ Phase A → Scope: ticket + spec liên quan
④ Phase B → Verify code: bỏ/thêm màn
⑤ Phase C → Decision audit matrix
⑥ Nhánh A (có draft BA) hay B (trống)
⑦ Draft REQ + Q&A — chưa ghi file
⑦.5 Preview Gate → BA OK
⑧ Ghi requirements.md + qa-proposed.md
⑨ accuracy-checklist.md — BẮT BUỘC
⑩ Decision audit → Q hoặc「Đã chốt」/「Không hỏi」
⑪ validate_qa.py → validate_requirements.py
⑫ sync_req_to_sheet.py → 1.REQ; ghi 2b; color_qa_priority.py
⑬ Cổng chất lượng router §4, ERROR = 0
```

**Decision audit** (mỗi bullet Update): Dev implement không hỏi KH — có kẹt không? Có → gen Q. Trace downstream theo loại DELTA (option/export/filter/rule/setting) — không mirror ticket Released. Chi tiết Phase A/B/C: [`impact-analysis-checklist.md`](references/impact-analysis-checklist.md) §2.

**`qa-proposed.md` bắt buộc:** DELTA · confirmed screens · decision audit ·「Không hỏi」+ lý do · Q JP map 1-1 · trace code/spec (**không** copy vào Description REQ).

---

## Mode B — Update REQ theo Q&A

Trigger: Q Resolved/Done/Rejected, hoặc `Áp dụng Q&A #{id}`.

```text
①.0 python scripts/qa_apply_tracker.py status {ticket} — lọc Q# CẦN ÁP (bỏ qua Q# đã áp đúng, hash khớp)
① Kiểm tra sửa tay requirements.md → xem §BA sửa tay
② Lọc Q đã trả lời rõ trong danh sách CẦN ÁP (bỏ New/Doing/mơ hồ)
③ Map Q → bullet Update; ghi đúng REQ id
④ Diff preview — chưa ghi file
④.5 Preview Gate → BA OK
⑤ Ghi file — KHÔNG đụng「Hiện tại」/ REQ ngoài phạm vi
⑤.5 python scripts/qa_apply_tracker.py mark {ticket} --q <id>… --req <id>… — đánh dấu Q vừa áp
⑥ Sync: --update-col yyyy/mm/dd --allow-req <id>… (REQ đã Approved)
⑦ Hash lệch sau Edit tool → --ack-ba-edit (xem investigation-req-sync §3.5)
```

**REQ chưa từng Approved (In Progress):** hoàn thiện draft lần đầu — **không** tạo cột Update, **không** cần `--allow-req`. REQ đã Approved đổi tiếp → bắt buộc guard. **Cấm find & replace hàng loạt** trên cả file (FC-07 #273663). Chi tiết guard, cột Update, BA sửa tay: [`investigation-req-sync.md`](references/investigation-req-sync.md) §3.

**Ticket nhiều Q&A / Status đổi qua lại (chốt BA 2026-08-25, #273969):** `qa_apply_tracker.py` lưu **hash câu trả lời** theo từng Q# vào `.skill-state.json` (không đụng `requirements.md`/`qa-proposed.md`/Sheet) — Q# đã áp mà câu trả lời **không đổi** dù Status lặp lại Resolved/Done nhiều lần → bỏ qua, không đọc lại; câu trả lời **bị sửa** sau khi đã áp (dù Status không đổi) → tự quay lại CẦN ÁP; Q# **Rejected sau khi đã lỡ áp** → báo riêng "cần rà gỡ" khỏi REQ. Không thay thế việc đọc hiểu nội dung — chỉ là lưới an toàn phụ để không đọc sót/áp trùng khi ticket có hàng chục Q&A.

---

## Case A / Case B — spec màn hình

| | Khi nào | Làm gì |
| - | ------- | ------ |
| **Case A** | Màn **chưa có** `docs/specs/at00xx.md` | Bàn giao `drjoy-attendance-ba` GenSpec |
| **Case B** | Ticket **Released** + BA lệnh update | Map REQ → item spec; chỉ sửa item đổi |

Chi tiết: [`spec-generation-flow.md`](references/spec-generation-flow.md). Case B **cần lệnh BA rõ** — Released không tự động ghi spec.

---

## Dual-file + Q&A validate

**Master** = `docs/tickets/{id}/requirements.md`. **Mirror** = Sheet `1.REQ`. Sửa `.md` → sync **cùng lượt** — không ghi Sheet bằng MCP (mất bold).

```bash
python scripts/sync_req_to_sheet.py {ticket}
# Phải thấy: ...da doc lai Sheet — khop voi .md

python scripts/check_md_sheet_sync.py {ticket}   # kiểm tra độc lập

python scripts/validate_qa.py docs/tickets/{id}/qa-proposed.md
python scripts/color_qa_priority.py {id}
```

Ticket mới: tạo `docs/tickets/{id}/sheet.json` → `{"spreadsheet_id": "..."}`. Chi tiết sync/format: [`investigation-req-sync.md`](references/investigation-req-sync.md), Q&A: [`investigation-qa-sync.md`](references/investigation-qa-sync.md).

---

## NEVER (nóng — đủ bảng: [`never-landmines.md`](references/never-landmines.md))

- Không gen `## BA-ONLY` trong `requirements.md` — ghi chú BA → `meta.md` / `qa-proposed.md`.
- Không ghi đè draft BA / REQ / Sheet / spec khi không chắc → confirm BA.
- Không find & replace hàng loạt Mode B; không sửa REQ ngoài `--allow-req`.
- Không sync thiếu lượt; không ghi file trước Preview Gate OK.
- Không gen Q&A mirror Released; không hỏi ngoài DELTA.
- Không「theo SRS」trong Description; không tách REQ theo layer.
- Không sửa `docs/specs/` trừ lệnh Case B; không DoD/Test trong REQ.

---

## Cấu trúc REQ — tóm tắt

| Nhánh | Khi nào | Rule |
| ----- | ------- | ---- |
| **A** | `1.REQ` có draft BA | Bám khung BA — refine only |
| **B** | `1.REQ` trống | Gen từ ma trận Phase B/C |

Mặc định **1 REQ / màn hình**; tách chỉ khi **≥2 cụm độc lập**. Chi tiết: [`req-structure.md`](references/req-structure.md). Skill **không cam kết 100%** — BA review bắt buộc.

---

## BA Reader — đọc như Dev·TE lần đầu

1. Tiêu đề MH + `(VN)` đúng `terminology.md`.
2. Description đủ Hiện tại → Update; quyết định chờ Q&A ghi rõ Notes/bullet.
3. Không thuật ngữ nội bộ skill trên Sheet (`Không hỏi`, `FC-…`).
4. Không DoD / Test / chỉ dẫn Dev kỹ thuật trong Description.
5. Bug: 1.1/1.2 tách rõ; mỗi ý một hàng Sheet.
6. Q&A JP: không tiếng Anh chen; High tô đỏ sau sync.
7. `.md` ↔ Sheet khớp (`check_md_sheet_sync.py` PASS).

Checklist máy: [`checklist-handoff.md`](references/checklist-handoff.md).

---

## Trigger / RACI

| Lệnh | Workflow |
| ---- | -------- |
| `Phân tích ticket Redmine #{id}` | Mode A |
| `Áp dụng Q&A #{id}` | Mode B |
| `Merge spec #{id}` / `Update spec #{id}` | Case B |
| `Điền nguyên nhân BA bug #{id}` | Bug → `bug-template.md` |

| Việc | Agent | BA |
| ---- | ----- | -- |
| Draft REQ + Phase A/B/C + Q&A | R | A review |
| Sync `1.REQ` + `2b` | R | A review |
| Update `docs/specs/` (Case B) | R khi có lệnh | **A ra lệnh** |
