# Skill tạo Requirement — Tổng hợp hiện trạng (2026-08-03)

> Tài liệu tổng hợp sau Phase 0 + pilot #259352 / #218044 + review BA + chốt 4 phần (Web↔Mobile, Bug, Spec-delta, Payroll).  
> Skill path: `.cursor/skills/drjoy-ticket-requirements/`

---

## 1. Mục đích

Từ **ticket Redmine** (+ link Description, code/spec khi cần) tạo:

1. **Dev:** `requirements.md` — REQ tiếng Việt cho Dev/TE (team VN)  
2. **Bug:** draft theo `1.VN_Report`（Mode A chỉ auto 1.1 + 1.2）  
3. **Q&A `2b` tiếng Nhật** trên Investigation  
4. **Update SRS** — sửa **trực tiếp** `docs/specs/at00xx.md` **chỉ khi BA lệnh**（không tạo spec-delta riêng）

**Không** thay GenSpec SRS trong Mode A/B; **không** DoD / DEV / Test; **không** dịch spec tính lương chi tiết（BA）.

| Skill | Việc |
| ----- | ---- |
| `drjoy-ticket-requirements` | REQ / Bug / Q&A / **update SRS khi BA lệnh** |
| `drjoy-attendance-ba` (GenSpec) | Spec SRS `docs/specs/at00xx.md` |

---

## 2. Cấu trúc file skill

| File | Vai trò |
| ---- | ------- |
| `SKILL.md` | Entry: Mode A/B, tracker, NEVER, triggers |
| `references/SUMMARY.md` | Template Phase 0 + mở rộng |
| `references/CURRENT-STATE.md` | File này |
| `references/requirements-template.md` | Format bảng REQ Dev + BA-ONLY |
| `references/qa-template.md` | Q&A 2b |
| `references/qa-coverage-checklist.md` | **Checklist độ phủ Q&A** A～E + UI filter state |
| `references/impact-analysis-checklist.md` | **Impact analysis** — trace luồng, ma trận MH, domain F～J（bước 0 Mode A） |
| `references/code-investigation.md` | **Grep code** khi chưa có SRS — repo, pattern, bắt buộc/khuyến nghị |
| `references/writing-rules.md` | Văn phong |
| `references/terminology.md` | Từ điển Attendance |
| `references/investigation-req-sync.md` | **Sync tab `1.REQ`** — partial bold, MIDDLE, script |
| `references/reference-documents.md` | **Mục 2 Reference Documents** — Figma/slide/spec links |
| `references/web-mobile-mapping.md` | **Web↔Mobile** — quy tắc + bảng cặp |
| `references/bug-template.md` | **Bug** — `1.VN_Report`, ai điền gì |
| `references/srs-update-flow.md` | **Update SRS in-place** khi BA lệnh（đúng item; không spec-delta） |
| `references/ticket-type-router.md` | Router template + cổng chất lượng theo loại ticket |
| `references/req-structure.md` | **Cấu trúc REQ** — Nhánh A/B; tách hàng |
| `references/req-qa-traceability.md` | **REQ → Q&A Decision audit** — DELTA, traceability, góc BA senior |
| `references/fail-cases.md` | **Fail cases** — FC-01～06 học từ ticket thật |
| `references/config.example.md` | Path / Sheet ID mẫu |
| `references/investigation-qa-sync.md` | **Ghi Q&A lên Investigation**（Mode A bắt buộc） |
| `scripts/validate_requirements.py` | Validate `requirements.md` trước handoff |
| `scripts/sync_req_to_sheet.py` | Sync REQ + Reference → Sheet `1.REQ` |

---

## 3. Output & kiến trúc

| Artifact | Nơi | Ai đọc |
| -------- | --- | ------ |
| REQ master | `docs/tickets/{id}/requirements.md` | Dev / TE / BA VN |
| Bug report | `docs/tickets/{id}/bug-report.md` (+ Sheet `1.VN_Report`) | Dev / TE / BA |
| Spec notes（tuỳ） | `docs/tickets/{id}/meta.md` | BA |
| Pilot | `docs/tickets/{id}-pilot/` | BA check |
| Q&A production | Investigation `2b` / `2.Q&A`（**Mode A tự ghi**） | JP |
| Q&A backup | `qa-proposed.md` | BA review |
| SRS master | `docs/specs/at00xx.md` | Update **chỉ** lệnh BA |

---

## 4. Mode A / Mode B / Merge

```text
Mode A 「Phân tích ticket #…」
  → requirements.md（repo）— §1 REQ + §2 Reference Documents
  → sync tab **`1.REQ`**（script hoặc MCP + partial bold）
  → Q&A 2b → **ghi Investigation Sheet** + qa-proposed.md
  → KHÔNG sửa docs/specs/; KHÔNG tạo spec-delta

Mode B 「Áp dụng Q&A #…」
  → Resolved/Done: update REQ
  → Rejected: bỏ xử lý trong REQ
  → New/Doing: bỏ qua

「Merge spec #…」/「Update spec #…」（lệnh BA）
  → Sửa trực tiếp docs/specs/at00xx.md
  → Thừa xóa / thiếu thêm / sai thay — đúng item; không đụng item khác
  → Màn chưa có SRS → báo GenSpec
```

**An toàn chỉ định ticket:** TH1 confirm BA; không Closed khi answer mơ hồ; pilot / lịch sử chỉ khi BA nói rõ.

---

## 5. Web ↔ Mobile（chốt）

- **Đọc Sheet live** mỗi lần phân tích（URL trong `web-mobile-mapping.md`）.  
- Tách rõ Web/Mobile → chỉ phạm vi ticket.  
- Chỉ Web + có cặp Mobile + có thể ảnh hưởng → ghi thêm Mobile（tách sau nếu cần）.  
- Không bịa khi mapping trống. Ghi đè không chắc → **confirm BA**.

---

## 6. Bug（chốt）

| Mục | Ai / Skill |
| --- | ---------- |
| Output | **Ghi thẳng Sheet `1.VN_Report`** |
| 1.1, 1.2 | Mode A **auto** |
| 2. 暫定対処 | Cách **tạm thời** để user vẫn thao tác / data đúng khi **chưa fix triệt để**. Skill draft khi rõ; **không điền được / không chắc** → confirm BA hoặc **báo không tự điền được** |
| 3.x（Dev/TE） | Sau điều tra — Dev/TE |
| 3.4 / 3.5 / 4（BA sai/thiếu spec） | **BA** thủ công hoặc lệnh skill |
| Ghi đè ô đã có | Không chắc → **confirm BA** |

---

## 7. Update SRS（chốt — thay spec-delta）

- Mode A/B: **không** tạo `spec-delta-*.md`; **không** sửa `docs/specs/`.  
- BA lệnh Merge/Update spec → sửa **trực tiếp** `docs/specs/at00xx.md`: thừa xóa, thiếu thêm, sai thay — **đúng item**, không ảnh hưởng item khác.  
- **Chưa có SRS** → không tạo file; báo BA GenSpec.  
- Nhiều màn → sửa từng file `at00xx.md` theo lệnh.  
- Chi tiết: `srs-update-flow.md`.

---

## 8. Payroll（chốt）

- Heuristic **chỉ text**; không chắc → confirm BA trước khi triển khai.  
- Mới = overview + link spec; sửa = REQ chi tiết.  
- Dịch sheet cột lương: **BA**.

---

## 9. Format REQ Dev & Q&A（2026-08-03）

- Một bảng HTML; **Hiện tại:** / **Update:**（trong ô Description `.md`）; bullet `•`; BA-ONLY → gỡ handoff VN.
- **Cột Sheet `Update yyyy/mm/dd`:** Mode A **không có**; Mode B thêm khi Q&A đổi REQ — `Giữ nguyên` / gạch cũ + mới xanh（[`investigation-req-sync.md`](investigation-req-sync.md)）.
- **Bold MD:** chỉ tiêu đề MH + `Hiện tại:` + `Update:` — Sheet sync **partial bold**（`textFormatRuns`）, không bold cả ô.
- **Căn dọc:** `vertical-align:middle` trên `<td>`; Sheet cột C～I = **MIDDLE**.
- **Mục 2 Reference Documents:** Figma / slide / spec link BA gắn → bảng `# | URL | 備考/Notes | 記入日` — sync cùng tab `1.REQ`.
- JP kèm `（VN）`; `phê duyệt` → `approve`; 休暇簿 → Dayoff Report; 勤務管理簿 → Work Report; 年間出勤簿 → Work Report theo năm.
- Q&A Status: **New / Doing / Resolved / Done / Rejected**（Mode A ghi **New**）

---

## 10. Thuật ngữ

- `references/terminology.md` — sync tay GenSpec.  
- 休暇付与 = Cấp quỹ nghỉ; 付与 một mình = cấp phép / cấp quỹ.

---

## 11. Pilot / ticket đã chạy

| Ticket | Path | Ghi chú |
| ------ | ---- | ------- |
| #259352 | `docs/tickets/259352-pilot/` | Slide; không Investigation |
| #218044 | `docs/tickets/218044-pilot/` | Historical baseline; văn phong |
| #273541 | `docs/tickets/273541/` | Dev test; 3 REQ + Figma ref; sync `1.REQ` |
| #273663 | `docs/tickets/273663/` | Dev; 7 REQ + 3 Reference; sync `1.REQ` |
| #272614 | `docs/tickets/272614/` | Dev M; **2 REQ** AT0073+AT0029; fail-cases FC-01/02; Mode A draft ~7′ |
| #273987 | `docs/tickets/273987/` | Bug `1.VN_Report`（thread riêng） |

**Quy tắc Sheet:** chỉ ghi Investigation của **ticket clone/test** — không ghi ticket production gốc khi pilot.

---

## 12. Việc kỹ thuật

- [x] Quy trình sync REQ tab `1.REQ`（`investigation-req-sync.md` + `sync_req_to_sheet.py`）
- [x] Mục 2 Reference Documents（`reference-documents.md`）
- [x] Partial bold + vertical MIDDLE trên Sheet
- [x] `validate_requirements.py` + fixtures
- [ ] Mode B end-to-end Sheet thật（Closed）ổn định — **cột Update** insert + gạch/xanh
- [ ] Generalize `sync_req_to_sheet.py` — spreadsheet ID từ config/Redmine thay vì dict hardcode

---

## 13. Trigger BA

| Lệnh | |
| ---- | - |
| `Phân tích ticket #…` | Mode A |
| `Áp dụng Q&A #…` | Mode B |
| `Merge spec #…` / `Update spec #…` | Update trực tiếp `docs/specs/` |
| `Điền nguyên nhân BA bug #…` | VN_Report phần BA |
| `Pilot …` / `code trước khi sửa` | Pilot (± lịch sử） |

---

## 14. Điểm đã chốt thêm（2026-07-29）

1. Bug output → Sheet `1.VN_Report`.  
2. Mục 2 = workaround **tạm thời cho user**（vẫn thao tác / data đúng khi chưa fix triệt để）; không điền được / không chắc → confirm BA hoặc báo không tự điền được.  
3. Spec update: **không** spec-delta; in-place `docs/specs/` **chỉ** lệnh BA; đúng item.  
4. Payroll → chỉ text; không chắc → BA.  
5. Mapping → đọc Sheet live; ghi đè không chắc → BA.  
6. Nhiều màn → sửa từng `at00xx.md` khi BA lệnh.

### Open còn lại（nếu có）

- (Không bắt buộc) Bổ sung heuristic payroll theo Epic/relates sau này.  
- Implement MCP ghi Sheet `1.VN_Report` ổn định.

### Ticket test — đối chiếu Q&A sheet cũ（ngoại lệ, không đưa vào Mode A）

Chỉ khi BA **chỉ định rõ** ticket test đã Q&A trước（vd. #273541 copy #259352）:

1. Mode A vẫn gen Q&A **đầy đủ** trên Investigation **của ticket test**.
2. **Sau đó**（lệnh BA / bước riêng）: đọc sheet Q&A ticket gốc → câu **New** trên sheet test nếu **cùng nội dung** đã có 回答 → chuyển **Done** + copy answer; update `requirements.md`（Mode B một lần）.
3. Ticket **mới hoàn toàn** sau này: **chỉ** làm việc trên sheet Q&A của chính ticket đó.

### Chất lượng REQ/Q&A ticket mới（không có sheet BA đối chiếu）

Skill **đủ** để gen chi tiết **nếu** agent:

1. Chạy [`impact-analysis-checklist.md`](impact-analysis-checklist.md)（trace + ma trận + grep SRS + F～J）**trước** Q&A.
2. Rà `qa-coverage-checklist.md`（A→E, gồm UI filter state）.
3. Viết REQ theo `writing-rules.md` + `requirements-template.md`.
4. Đọc `terminology.md` — không tự dịch lại.
5. Mode B apply Q&A → **備考** / **Update**.

**Thiếu bước 1**（chỉ slide + checklist export）→ hay bỏ sót approve/unapprove, MH phụ（AT0049）, batch, record convert — **không phải** do thiếu Q&A cũ.
