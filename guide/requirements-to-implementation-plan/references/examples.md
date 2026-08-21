# Implementation plan — example excerpt

Abbreviated sample for `@requirements-to-implementation-plan`. Full template: [plan-template.md](plan-template.md).

## Metadata (filled)

| Mục | Nội dung |
|-----|----------|
| Ticket | #257031 |
| Source | `docs/tickets/257031/requirements.md` |
| Screens | AT0073 |
| Repo chính | service-attendance, service-web-front |
| Ticket type | Dev thường |
| Risk | Medium |
| Status | Draft plan — chưa implement |

## §1 Scope + DoD (excerpt)

**In scope**
- REQ-1: Thêm dropdown `処理状態` trên AT0073
- REQ-2: Export CSV theo filter mới

**Out of scope**
- REQ-3 `(Tham khảo — đã Release, ticket này không sửa)`

**Definition of Done**
- [ ] REQ-1, REQ-2 có code evidence + test
- [ ] `@requirement-verification` ✅
- [ ] Self-review không Critical

## §0 Clarification — resolved (excerpt)

| # | Câu hỏi | Severity | Kết quả |
|---|---------|----------|---------|
| 1 | Default filter = `すべて`? | Non-blocking | Resolved: yes, per REQ Update |

## §2 REQ mapping (excerpt)

| REQ | Delta | Layer |
|-----|-------|-------|
| 1 | Dropdown + query | web-front, attendance |
| 2 | Export filter | verify + regression test |

## §4 Logic vs code (excerpt)

| # | Hiện tại (grep) | Spec mới | Cần sửa? |
|---|-----------------|----------|----------|
| 1 | `AttendanceQueryService.java:120` — no status filter | Thêm `処理状態` | **Có** |

## Phase overview (excerpt)

| Phase | Scope | Deliverable |
|-------|-------|-------------|
| 1 | Domain query + repo | Filter by status in gRPC |
| 2 | Web-front API | REST param → gRPC |
| 3 | Tests | Matrix T1–T4 |

## Chat output after Write

```markdown
**Risk: Medium** — filter touches shared query used by export.
- 2 REQs mapped; 0 blockers open.
- Screens: AT0073
- Grep: status filter not in AttendanceQueryService yet.
Full plan: `cursor-docs/#257031-at0073-filter-status-implementation-plan.md`

Plan ready — In scope: 2 · Out of scope: 1 · DoD: 4 items.
Reply **approve plan** to proceed to impact analysis.
```
