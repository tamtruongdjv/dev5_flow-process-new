# Requirement verification — worked example (#257031)

Plan: filter `処理状態` on AT0073 — 2 REQs in scope, 1 out of scope.

## Traceability matrix (filled)

| REQ | Update bullet | Code evidence | Test | Status |
|-----|---------------|---------------|------|--------|
| 1 | Dropdown + filter query | `AttendanceQueryService.java:88`, `CustomAttendanceRepositoryImpl.java:142` | T1, T2, T3 | ✅ |
| 2 | Export respects filter | No prod change (verify-only) | T4 `ExportServiceTest#testExport_whenFilterApplied_…` | ✅ |

## DoD: 6/6

All plan DoD checkboxes mapped — verification passes.

## Scope drift: none

Only files listed in plan §6 modified.

## User gate

```
→ Reply **verify OK** to proceed to @self-review
```

## Partial example (⚠️)

| REQ | Status | Note |
|-----|--------|------|
| 1 | ⚠️ Partial | Happy path ✅; edge case "empty status list" no test — user may waive if Low priority |

Do not mark **`verify OK`** for High-priority REQ with ❌ Gap without explicit user waive.
