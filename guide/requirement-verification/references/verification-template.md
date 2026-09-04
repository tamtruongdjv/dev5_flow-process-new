# Requirement verification — template

Write to `cursor-docs/#{ticket}-req-verification.md` for large tickets, or use this table in chat.

## Metadata

| Mục | Nội dung |
|-----|----------|
| Ticket | #{id} |
| Plan | `cursor-docs/…-implementation-plan.md` |
| Verified | YYYY-MM-DD |
| Verifier | User **`verify OK`** in chat |

## Traceability matrix

| REQ | Update bullet (delta) | Code evidence | Test ID / method | Status | Note |
|-----|----------------------|---------------|------------------|--------|------|
| 1 | Dropdown `処理状態` | `AttendanceQueryService.java:88` | T1 `…Test#test…` | ✅ Covered | |
| 1 | Option `処理済み` | `CustomAttendanceRepositoryImpl.java:142` | T2 | ✅ Covered | |
| 2 | Export theo filter | — verify-only | T4 regression | ✅ Covered | No code change |
| 3 | Option B (edge) | `FooService.java:201` | — | ❌ Gap | Missing test |

**Status values**

| Status | Meaning | Gate |
|--------|---------|------|
| ✅ Covered | Code + test (or verify-only with regression) | OK |
| ⚠️ Partial | Code exists; test missing **non-critical** option | User waive or fix |
| ❌ Gap | In-scope REQ/bullet without code or required test | Block **`verify OK`** unless user waives |
| ⏸ Blocked | Q&A treo in plan §0 | Out of implement scope |

## Definition of Done cross-check

| DoD item (from plan §1) | Evidence | OK? |
|-------------------------|----------|-----|
| Mọi REQ in-scope có code | REQ-1, REQ-2 rows above | ✅ |
| Mọi REQ in-scope có test | REQ-1 ✅; option B ❌ | ⚠️ |
| Self-review no Critical | Pending Step 5 | — |

## Scope drift

| Check | Result |
|-------|--------|
| Files changed not in plan §6 | `{none \| list}` |
| Work for Out-of-scope REQ | `{none \| REQ-3 ref only}` |

## Chat closure (mandatory)

```markdown
**Requirement verification (#{ticket})**
| REQ | Status | Note |
|-----|--------|------|
| 1 | ✅ | … |
| 2 | ✅ | verify-only |
| 3 | ❌ Gap | no test option B |

DoD: 5/6 items satisfied.
Scope drift: none

→ Reply **verify OK** to proceed to self-review, or list fixes needed.
```
