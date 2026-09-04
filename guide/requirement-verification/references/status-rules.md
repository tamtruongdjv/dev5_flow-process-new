# Status rules — traceability matrix

## Status definitions

| Status | Code | Test | When to use |
|--------|------|------|-------------|
| ✅ Covered | Required (`file:line` or `Class#method`) | Required (T-id) | Happy path + spec met |
| ✅ Covered (verify-only) | `—` allowed | Regression required | Plan §0 verify-only |
| ⚠️ Partial | Present | Missing non-critical edge | Low priority option only |
| ❌ Gap | Missing or incomplete | Missing for High bullet | Block `verify OK` |
| ⏸ Blocked | N/A | N/A | Q&A treo in plan §0 |

## Priority → gate

| REQ Priority (plan) | ❌ Gap blocks verify? | ⚠️ Partial allowed? |
|---------------------|----------------------|---------------------|
| High | **Yes** | Only with explicit waive |
| Normal | Yes for missing main bullet | Yes for edge option |
| Low | Waive with note | Yes |

## Waive template (user must type explicitly)

```markdown
waive gap REQ-3 option B: Low priority edge — accept for this release
```

Document waive in matrix **Note** column and chat.

## Evidence quality bar

| Evidence | Accept | Reject |
|----------|--------|--------|
| Code | `FooService.java:88` | "implemented in service" |
| Test | `T2 FooServiceTest#testBar` | "has tests" |
| DoD item | Link to matrix row or self-review pending | Unchecked without note |

## Scope drift severity

| Finding | Severity | Action |
|---------|----------|--------|
| File ∉ plan §6 | 🔴 | List for self-review Critical |
| Out-of-scope REQ code | 🔴 | Revert or revise plan |
| In-scope REQ no evidence | ❌ Gap | Fix or waive |
