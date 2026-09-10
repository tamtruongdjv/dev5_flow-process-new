# Edge cases & negative tests — checklist

Use when building test matrix from REQ **Update** bullets or changed method signature.

## From spec (requirements Update bullets)

| Spec signal | Test cases |
|-------------|------------|
| Bullet cấp 1 | ≥1 happy-path test |
| Bullet cấp 2 (option) | **1 test per option** minimum |
| `<code>` enum/label values | Parametrize or separate test per value |
| "mặc định" / default | Test default state + change from default |
| "Không cần sửa" REQ | Regression test — behavior unchanged |
| Date boundary / 月末 / 翌月 | DatesUtils boundary + timezone JST |
| "toàn bệnh viện" scope | No office-specific branch unless spec says otherwise |

**Do not test:** `chờ chốt Q&A`, `(Tham khảo — đã Release…)`.

## Null & empty (NPE checklist → tests)

| Scenario | Expect |
|----------|--------|
| `@NonNull` param — null | `IllegalArgumentException` or documented behavior |
| Repository returns null | Handled path — no NPE |
| Empty list from repo | `Collections.emptyList()` path / zero count |
| null collection argument | Empty result or validation error |
| Optional empty | `orElse` / `orElseGet` / throw — match production |
| Blank string (`Strings.EMPTY`) | Validation or early return |

## Boundary values

| Type | Cases |
|------|-------|
| Numeric count/minute | 0, 1, max allowed, max+1 |
| Date range query | start of day, end boundary ($lt next day),跨 day |
| Pagination | page=0, empty page, last page |
| List size | empty, single, many |
| Flag boolean | true, false, both code paths |

## gRPC / service layer

| Scenario | Test |
|----------|------|
| Missing officeId | INVALID_ARGUMENT or domain validation |
| Invalid enum value | Rejected or mapped to default — match spec |
| Partial proto fields | Defaults applied (`Strings.nvl`) |
| Mock repo throws | Propagates as domain/status exception — not generic catch Exception |

## Batch / job

| Scenario | Test |
|----------|------|
| Empty target set | Job completes; count logs 0 |
| Partial failure | onError path; no partial commit if spec forbids |
| Command-line args missing | Default or fail fast per job rules |

## Payroll calculator

| Scenario | Test |
|----------|------|
| New field | Assert in DayWorkingTime*ForPayrollTest fixture |
| Day with no request | Default / zero per setEmptyDefaultValue |
| Month aggregate | Sum boundary; empty month |

Route ticket type first → [payroll-test-routing.md](payroll-test-routing.md). Follow [guide-attendance-payroll-instruction-tests.mdc](../../../rules/guide-attendance-payroll-instruction-tests.mdc) for new hospital — do not copy unrelated hospital test wholesale.

## Test quality bar

```
- [ ] Each new public method: happy + ≥1 negative/edge
- [ ] Each REQ Update bullet in scope: traced to ≥1 test method name
- [ ] Assertions on business outcome — not only "no exception"
- [ ] Mocks verify interaction when side effect matters (save, delete)
- [ ] Test name or JavaDoc states REQ/scenario id (T1, REQ-2-option-B)
- [ ] No flaky time — inject fixed Date/Calendar or use helper
- [ ] @Before data shared — do not mutate across tests
```

## Anti-patterns

- Test only `assertNotNull(result)`
- One giant test for entire REQ
- Copy-paste test from other hospital/package without adapting asserts
- Real Mongo/HTTP in unit test (use mocks / @DataMongo only if project already does)
- Test private methods directly — test via public API
