# Full ticket example — @backend-test (#257031)

Filter `処理状態` on AT0073. End-to-end test session after `@backend-implementation` phases 1–2.

## Inputs

| Input | Value |
|-------|-------|
| Plan | `cursor-docs/#257031-at0073-filter-implementation-plan.md` |
| Changed classes | `AttendanceQueryService`, `CustomAttendanceRepositoryImpl`, `AttendanceGatewayService` |
| Module | `service-attendance` (primary); `service-web-front` (optional IT) |
| In-scope REQs | REQ-1 (filter dropdown), REQ-2 (verify-only export) |

## Step 1 — Select types

From [test-type-guide.md](test-type-guide.md):

- Service + repository query → **Unit** + **Repository**
- Verify-only REQ-2 → **Regression**
- No proto change this ticket → no Contract row

## Step 2 — Matrix (`cursor-docs/#257031-at0073-test-matrix.md`)

| ID | REQ | Scenario | Type | Input summary | Expected | Test method | Status |
|----|-----|----------|------|---------------|----------|-------------|--------|
| T1 | 1 | Option `すべて` | Unit | status=null | All office records | `testListByStatus_whenAll_returnsAll` | pass |
| T2 | 1 | Option `処理済み` | Unit | status=DONE | Filtered subset | `testListByStatus_whenDone_returnsSubset` | pass |
| T3 | 1 | Null officeId | Unit | officeId=null | Validation error | `testListByStatus_whenOfficeIdNull_throws` | pass |
| T4 | 1 | Mongo criteria | Repository | status=DONE | Query uses STATUS field | `testFindByOfficeIdAndStatus_whenDone` | pass |
| T5 | 2 | Export unchanged baseline | Regression | no filter param | Same row count as before | `testExport_withoutFilter_unchanged` | pass |

Validate:

```bash
python .cursor/skills/backend-test/scripts/validate_test_matrix.py cursor-docs/#257031-at0073-test-matrix.md
```

## Step 3 — Write tests

Follow [example-test.md](example-test.md) — match `AttendanceQueryServiceTest` style in same package (JUnit 4 or 5 per sibling).

JavaDoc on each test: `T1 / REQ-1: Option すべて …` — feeds `@requirement-verification` traceability.

## Step 4 — Run

```bash
mvn -pl service-attendance -Dtest=AttendanceQueryServiceTest,CustomAttendanceRepositoryImplTest test
```

Multi-module (if web-front touched):

```bash
mvn -pl service-attendance,service-web-front -am -Dtest=AttendanceQueryServiceTest test
```

## Step 5 — Failure triage (example)

One run fails:

```markdown
**Test failure triage (#257031)**
| Test | Classification | Proposed action |
|------|----------------|-----------------|
| testListByStatus_whenDone_returnsSubset | Code defect | Fix enum mapping in AttendanceQueryService.java |
| testExport_withoutFilter_unchanged | Existing bug | Out of scope — confirm skip |

→ Proceed with fixes above? (Yes / adjust)
```

After fix → re-run same `-Dtest=` → update matrix **Status** column.

## Step 6 — Chat summary (STOP gate)

```markdown
**Tests: 5** — Unit 3, Repository 1, Regression 1
| ID | Method | Type | Status |
| T1 | testListByStatus_whenAll_returnsAll | Unit | pass |
| T2 | testListByStatus_whenDone_returnsSubset | Unit | pass |
| T3 | testListByStatus_whenOfficeIdNull_throws | Unit | pass |
| T4 | testFindByOfficeIdAndStatus_whenDone | Repository | pass |
| T5 | testExport_withoutFilter_unchanged | Regression | pass |
Failures triaged: none
Run: `mvn -pl service-attendance -Dtest=AttendanceQueryServiceTest,CustomAttendanceRepositoryImplTest test`

→ Confirm before `@requirement-verification`.
```

## Handoff to verification

Matrix column **Test method** + **Status** maps to `@requirement-verification` column **Test ID / method**.

User confirms → `@requirement-verification #257031` with plan + this matrix file.
