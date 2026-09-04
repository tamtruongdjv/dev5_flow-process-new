# Full verification walkthrough (#257031)

After `@backend-test` pass for filter + export verify-only.

## Step 1 — Matrix (filled)

| REQ | Update bullet | Code evidence | Test | Status |
|-----|---------------|---------------|------|--------|
| 1 | Dropdown `処理状態` | `AttendanceQueryService.java:88` | T1–T3 | ✅ |
| 1 | Option `処理済み` | `CustomAttendanceRepositoryImpl.java:142` | T2 | ✅ |
| 2 | Export filter | `— verify-only` | T4 regression | ✅ |

## Step 2 — DoD

| Item | OK? |
|------|-----|
| REQ code + test | ✅ |
| Verification | in progress |
| Self-review | pending |

→ **DoD: 4/6** (2 pending later steps — OK to report)

## Step 3 — Scope drift

```bash
python ../backend-implementation/scripts/check_scope_drift.py --plan cursor-docs/#257031-…-plan.md
# OK: 4 changed file(s) match plan references
```

Scope drift: **none**

## Step 4 — Artifact

Write `cursor-docs/#257031-req-verification.md` from [verification-template.md](verification-template.md).

## Step 5 — Validate + gate

```bash
python scripts/validate_traceability.py cursor-docs/#257031-req-verification.md
# OK: 3 REQ rows validated
```

Chat:
```markdown
**Requirement verification (#257031)**
| REQ | Status |
| 1 | ✅ |
| 2 | ✅ |
DoD: 4/6 (self-review pending).
Scope drift: none.
→ Reply **verify OK** for @self-review.
```

User: `verify OK` → proceed.

## Gap example (blocked)

| REQ | Status | Note |
|-----|--------|------|
| 1 | ❌ Gap | T2 missing for option `処理済み` |

→ Return `@backend-test`; do **not** ask verify OK.
