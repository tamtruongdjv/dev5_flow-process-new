# Payroll test routing

Use when plan or changed classes touch `*DayWorkingTimeCalculator`, `*MonthPayrollStrategy`, export keys `DAY_/MONTH_`, or payroll CSV.

## Decision table

| Ticket signal | Test approach | Skill / guide |
|---------------|---------------|---------------|
| **New hospital** (new OfficePrefix, new calculator class) | Full calculator UT + factory wiring | Peer skill `hospital-payroll-new-hospital` (tien.luu) |
| **Add column** — hospital **already exists** | Extend `DayWorkingTime*ForPayrollTest` fixture | `@attendance-payroll-add-field` |
| **Salary values from Google Sheet** | Generate fixture JSON → merge Java | `payroll-salary-unit-test` + sub-skill `payroll-salary-fixture-to-java` |
| **Week OT patterns from spec** | Pattern JSON → merge Java | `payroll-week-ot-unit-test` + `week-pattern-to-java` |
| **Verify-only** payroll behavior | **Regression** — assert export map unchanged except scoped field | Matrix Type = Regression |
| **Bug fix** in existing hospital calculator | Unit on changed method + fixture row for affected day | [guide-attendance-payroll-instruction-tests.mdc](../../../rules/guide-attendance-payroll-instruction-tests.mdc) |

## Hard stops

| Condition | Action |
|-----------|--------|
| New hospital ticket | Do **not** only copy nearest hospital test wholesale — use new-hospital skill |
| Q&A treo on payroll formula | Matrix row **blocked** — no oracle guess |
| Missing `_default.json` / fixture gap | Document in chat; ask user before waiving |

## Test type defaults

| Layer changed | Types |
|---------------|-------|
| Calculator method / field wiring | **Unit** + payroll fixture |
| Export column key only | **Unit** (assert map contains key + value) |
| Month aggregation strategy | **Unit** on `*MonthPayrollStrategy` |
| Proto payroll RPC (rare) | **Contract** + Unit |

## Fixture rules (existing hospital)

1. Copy **nearest field** in same `OfficePrefix` package — not another hospital.
2. Assert **business outcome** (minutes, count, flag) — not `assertNotNull`.
3. One fixture row per REQ option bullet (cấp 2) minimum.
4. Follow [edge-cases-checklist.md](edge-cases-checklist.md) § Payroll calculator.

## Example matrix rows

| ID | REQ | Scenario | Type | Test method |
|----|-----|----------|------|-------------|
| T1 | 1 | Day with allowance type 01 | Unit | `testDayWorkingTime_whenAllowance01_countsOne` |
| T2 | 1 | Empty day default | Unit | `testDayWorkingTime_whenNoRequest_zeroValue` |
| T3 | 2 | MONTH export key present | Unit | `testMonthPayroll_exportContainsAllowance01` |

## Integration

After payroll tests pass → `@requirement-verification` with fixture file path as **Evidence** where applicable.
