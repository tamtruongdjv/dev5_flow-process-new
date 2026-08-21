# Implementation Plan: {title — ngắn gọn từ ticket/REQ chính}

| Mục | Nội dung |
|-----|----------|
| Ticket | #{redmine_id} |
| Source | `{path/to/requirements.md}` (+ file phụ nếu có) |
| Screens | AT00xx, AT00yy |
| Repo chính | service-attendance, service-web-front, protobuf, … |
| Ticket type | Dev thường \| Payroll H1 \| Payroll H2 \| Màn hình mới |
| Handoff status | Handoff \| Draft (còn BA-ONLY / Q&A treo) |
| Risk | Low \| Medium \| High \| Critical |
| Created | YYYY-MM-DD |
| Status | Draft plan — chưa implement |

---

## 0. Hiểu nhanh / Assumptions

### Mục tiêu
{1–3 câu: ticket này làm gì, kết quả mong đợi}

### Assumptions
1. {assumption — ghi rõ nếu suy luận, chưa có trong spec; thêm sau khi user trả lời non-blocking hoặc `proceed with assumptions`}
2. …

### Open questions — resolved / waived
| # | Câu hỏi | Severity | Kết quả |
|---|---------|----------|---------|
| 1 | {câu hỏi đã hỏi user} | Blocking \| Non-blocking | Resolved: … / Waived: {lý do + rủi ro} |

*(Bỏ bảng nếu không có câu hỏi — ghi `Không có`.)*

### Blockers / Chưa chốt
| REQ | Bullet / Q&A | Hành động |
|-----|--------------|-----------|
| REQ-1 | `chờ chốt Q&A #1` — … | Không implement / không viết test cứng cho phần này |

### REQ không cần sửa code
| REQ | Lý do (từ Notes hoặc bullet Update) |
|-----|-------------------------------------|
| REQ-2 | Không cần sửa xử lý phía màn hình — chỉ verify |

---

## 1. Phạm vi

### In scope
- {bullet từ khối Update — loại bullet Tham khảo / Q&A treo}

### Out of scope
- {bullet đánh dấu `(Tham khảo — đã Release, ticket này không sửa)`}
- {REQ Status = Rejected / Deferred nếu có}
- {mọi thay đổi không map từ Update bullets — ghi rõ để self-review bắt scope creep}

**Scope control:** Mọi file/task phải trace về ít nhất một bullet **In scope** hoặc ghi **Out of scope** với lý do. Không để mơ hồ.

### Definition of Done

Ticket **Done** khi **tất cả** điều kiện sau thỏa (tick khi verify):

- [ ] Mọi REQ **In scope** có code evidence (`file:line` hoặc class#method)
- [ ] Mọi REQ **In scope** có ≥1 test (hoặc verify-only có regression test)
- [ ] `@requirement-verification` matrix ✅ (hoặc gap được user waive)
- [ ] `@backend-test` pass hoặc failure đã triage + user chấp nhận
- [ ] `@self-review` không còn Critical (hoặc user chấp nhận rủi ro)
- [ ] Không có thay đổi ngoài **In scope** (self-review scope check)
- [ ] {ticket-specific: e.g. payroll export column xuất hiện đúng key CSV}

*(Bổ sung bullet DoD cụ thể theo ticket — đây là checklist tối thiểu workflow.)*

### External inputs đã đọc
| File / link | Vai trò |
|-------------|---------|
| `docs/specs/at00xx.md` | Spec màn hình mới |
| Reference Documents URL | Figma / payroll spec |

---

## 2. REQ → Implementation mapping

| REQ | Screen | Priority | Delta (tóm tắt) | Loại thay đổi | Layer chính |
|-----|--------|----------|-----------------|---------------|-------------|
| 1 | AT00xx | High | Thêm dropdown `処理状態` | FE + API + query | web-front, attendance |
| 2 | AT00yy | High | Export theo filter | Verify only | — |

### REQ-1 — AT00xx {tên màn}
**Hiện tại (baseline):**
- {bullet tóm tắt — ngữ cảnh only}

**Update (delta → tasks):**
- [ ] {bullet cấp 1}
  - [ ] {bullet cấp 2 — option/test data}
- [ ] Phạm vi: toàn bệnh viện *(bullet cố định cuối)*

**Grep targets:** `処理状態`, `すべて`, …

---

## 3. Luồng xử lý

```mermaid
flowchart LR
  UI[AT00xx UI] --> API[service-web-front]
  API --> GRPC[service-attendance gRPC]
  GRPC --> DB[(MongoDB)]
```

*(Bỏ hoặc thay bằng bullet nếu ticket chỉ FE / chỉ batch.)*

---

## 4. Logic hiện tại vs spec mới

| # | Tình huống | Hiện tại (code/spec) | Spec mới (Update) | Cần sửa? |
|---|------------|----------------------|-------------------|----------|
| 1 | … | {cite file:line hoặc "chưa grep"} | … | Có / Verify / Đã khớp |

**Lưu ý:** 「Hiện tại」 trong requirements = baseline nghiệp vụ, **không** đồng nghĩa branch hiện tại đã khớp.

---

## 5. Phase overview

```mermaid
flowchart LR
  P1[Phase 1 Proto/Model] --> P2[Phase 2 Domain]
  P2 --> P3[Phase 3 API/FE]
  P3 --> P4[Phase 4 Test]
```

| Phase | Scope | Risk | Mergeable độc lập? |
|-------|-------|------|--------------------|
| 1 | … | Thấp | Có |
| 2 | … | Cao | Phụ thuộc Phase 1 |

---

## Phase 1 — {tên phase}

### 1.1 Proto (`protobuf/…`)
- [ ] {RPC / message / field}

### 1.2 Domain (`service-{domain}`)
- [ ] {entity / service / repository}

### 1.3 Web (`service-web-front`)
- [ ] {controller / gateway service / DTO}

### Deliverable Phase 1
{Điều kiện done có thể verify}

---

## Phase 2 — {tên phase}

*(Lặp cấu trúc tương tự.)*

---

## 6. File cần sửa (dự kiến)

| File | Thay đổi | REQ |
|------|----------|-----|
| [SomeService.java](path) | … | 1 |

*Cột REQ và path chỉ ghi sau khi grep xác nhận — nếu chưa investigate, ghi "TBD — Phase N".*

---

## 7. Unit / integration tests

| ID | Scenario | REQ | Layer |
|----|----------|-----|-------|
| T1 | Option `すべて` — hiển thị full list | 1 | FE/E2E |
| T2 | Option `処理済み` — filter đúng | 1 | API + DB |

### Không viết test cứng cho
- Bullet còn `chờ chốt Q&A #N`
- Bullet `(Tham khảo — đã Release, …)`

---

## 8. Rollback / Risk notes

- {1–3 dòng nếu Risk ≥ High}
- Payroll / grant leave / proto breaking → ghi rollback strategy

---

## 9. Checklist trước khi code

```
- [ ] Đã đọc đủ requirements.md + file phụ + spec linked
- [ ] Clarification gate passed — blocking questions resolved hoặc waived (§0)
- [ ] Không còn ## BA-ONLY (hoặc user chấp nhận implement phần đã chốt)
- [ ] Payroll H1/H2 hoặc màn mới — đã mở file spec đính kèm
- [ ] User approve plan này
- [ ] (Tuỳ chọn) @code-impact-analysis nếu proto/payroll/batch
```
