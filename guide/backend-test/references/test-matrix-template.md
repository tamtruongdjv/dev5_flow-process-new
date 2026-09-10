# Test matrix — template

Append to plan or write `cursor-docs/#{ticket}-{slug}-test-matrix.md`.

## Metadata

| Mục | Nội dung |
|-----|----------|
| Ticket | #{id} |
| Source plan | `cursor-docs/…-implementation-plan.md` |
| Test class(es) | `FooServiceTest`, `DayWorkingTimeXForPayrollTest` |
| Framework | Match sibling tests in same package |

## Matrix

Required columns: **ID**, **REQ**, **Scenario**, **Type**. Optional: **Status** (pass/fail/blocked/skip/pending) for handoff to `@requirement-verification`.

| ID | REQ | Scenario | Type | Input summary | Expected | Test method | Status |
|----|-----|----------|------|---------------|----------|-------------|--------|
| T1 | 1 | Option `すべて` — full list | Unit | filter=ALL | All records | `testFilterAll_returnsAllRecords` | pass |
| T2 | 1 | Option `処理済み` | Unit | filter=DONE | Subset | `testFilterDone_…` | pass |
| T3 | 1 | Null officeId | Unit | officeId=null | Validation error | `testGet_whenOfficeIdNull_throws` | pass |
| T4 | 2 | Export respects filter | Regression | filter applied | CSV rows match | `testExport_…` | pass |
| T5 | 1 | Proto field round-trip | Contract | status=DONE | Builder maps | `testListRequestsGrpc_…` | pending |

**Type:** Unit \| Integration \| Repository \| Contract \| Regression \| Happy \| Edge \| Negative

Validate before sign-off:

```bash
python .cursor/skills/backend-test/scripts/validate_test_matrix.py cursor-docs/#{ticket}-test-matrix.md
```

## Coverage map (after writing tests)

| Changed class/method | Tests covering it | Gap |
|----------------------|-------------------|-----|
| `FooService#bar` | T1, T3 | — |
| `FooService#baz` | — | **Need T5** |

## Run command

```bash
# Single class
mvn -pl service-attendance -Dtest=FooServiceTest test

# Package
mvn -pl service-attendance -Dtest=jp.drjoy.backend.attendance.service.FooServiceTest test
```

Adjust module path to target service. Report pass/fail in chat.

## Sign-off

```
- [ ] Every in-scope REQ Update bullet maps to ≥1 row
- [ ] Every option bullet (cấp 2) has distinct row
- [ ] edge-cases-checklist.md applied for changed layer
- [ ] Tests pass locally (or failure explained)
- [ ] No tests for Q&A treo / out-of-scope REQ
```
