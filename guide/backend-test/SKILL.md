---
name: backend-test
description: >-
  Plans and writes DrJoy backend tests — Unit, Integration, Repository, Contract,
  Regression — mapped to REQ/spec. Selects test types by layer; triages failures before
  fixing. Use for viết test, viết UT, test matrix, test coverage, mvn test, fixture payroll,
  test repository mongo, test batch job, test proto, regression verify-only, after
  @backend-implementation, plan §7 tests, contract test proto. STOP before @requirement-verification
  until user confirms pass or accepts triaged gaps.
---

# Backend Test

Map every in-scope REQ Update bullet → ≥1 test with explicit **type**. Details in references.

| Reference | Purpose |
|-----------|---------|
| [README.md](references/README.md) | Index — read first if unsure |
| [test-type-guide.md](references/test-type-guide.md) | Decision tree + layer → type |
| [test-matrix-template.md](references/test-matrix-template.md) | Matrix format + validate command |
| [full-ticket-example.md](references/full-ticket-example.md) | End-to-end #257031 session |
| [edge-cases-checklist.md](references/edge-cases-checklist.md) | Edge/negative cases |
| [example-test.md](references/example-test.md) | Unit + contract samples |
| [layer-test-examples.md](references/layer-test-examples.md) | Repository, IT, batch |
| [failure-triage.md](references/failure-triage.md) | Classify before fix |
| [troubleshooting.md](references/troubleshooting.md) | mvn / proto / module errors |
| [payroll-test-routing.md](references/payroll-test-routing.md) | Payroll calculator routing |

## Token budget

- Read [test-type-guide.md](references/test-type-guide.md) once per session; skip [layer-test-examples.md](references/layer-test-examples.md) if only Unit.
- Read [full-ticket-example.md](references/full-ticket-example.md) only when format unclear.
- Matrix → write file; chat = summary table only (≤10 rows visible).
- Max **2** test classes written per turn unless user asks full suite.
- On compile/env error → [troubleshooting.md](references/troubleshooting.md) before rewriting tests.

## Inputs (customize per run)

| Input | Required | Example |
|-------|----------|---------|
| Plan path or §7 matrix | Yes* | `cursor-docs/#257031-…-plan.md` |
| Changed classes / phase | Yes* | From `@backend-implementation` chat |
| `{module}` | For mvn | `service-attendance` |
| `{TestClass}` | For `-Dtest=` | `FooServiceTest` |

\*Or user describes expected behavior explicitly.

## Quick start

1. Select types → [test-type-guide.md](references/test-type-guide.md)
2. Build matrix → [test-matrix-template.md](references/test-matrix-template.md)
3. Apply [edge-cases-checklist.md](references/edge-cases-checklist.md)
4. Write tests → [example-test.md](references/example-test.md), [layer-test-examples.md](references/layer-test-examples.md)
5. Run `mvn -pl {module} -Dtest={TestClass} test` — issues → [troubleshooting.md](references/troubleshooting.md)
6. Fail → [failure-triage.md](references/failure-triage.md) — **no blind prod fix**
7. Validate: `python scripts/validate_test_matrix.py cursor-docs/#{ticket}-test-matrix.md`
8. Chat summary → **STOP** for user before `@requirement-verification`

## Hard stops

| Condition | Action |
|-----------|--------|
| No plan/spec/behavior | Ask expected I/O |
| Q&A treo bullet | Matrix row blocked |
| Payroll ticket | [payroll-test-routing.md](references/payroll-test-routing.md) — pick correct skill |
| Auto-proceed after fail | Forbidden |

## Quality gate

```
- [ ] Matrix: every in-scope Update bullet → row with Type
- [ ] validate_test_matrix.py pass (if matrix file written)
- [ ] Failures triaged + user confirmed fixes/skips
- [ ] User confirmed tests OK or accepted gaps
```

## Chat shape

```markdown
**Tests: {N}** — Unit {n}, Contract {n}, …
| ID | Method | Type | Status |
| T1 | test… | Unit | pass |
Failures triaged: {none | …}
Run: `mvn -pl … -Dtest=… test`
→ Confirm before `@requirement-verification`.
```

Matrix **Test method** column → `@requirement-verification` **Test ID / method**.

## Anti-patterns

- Proto change without Contract row
- `assertNotNull` only
- Prod fix without triage
- Skip verification because "mostly green"

## Integration

| When | Next |
|------|------|
| User confirms tests / gaps | `@requirement-verification` |
| Code defect from triage | `@backend-implementation` then re-test |

## Scripts

| Script | Usage |
|--------|------|
| [validate_test_matrix.py](scripts/validate_test_matrix.py) | Required columns, Type enum, duplicate ID check |
