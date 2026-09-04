---
name: backend-test
description: >-
  Plans and writes DrJoy backend tests — Unit, Integration, Repository, Contract,
  Regression — mapped to REQ/spec. Selects test types by layer; triages failures before
  fixing. Use for viết test, test matrix, test coverage, mvn test, after @backend-implementation,
  plan §7 tests, regression test, contract test proto. STOP before @requirement-verification
  until user confirms pass or accepts triaged gaps.
---

# Backend Test

Map every in-scope REQ Update bullet → ≥1 test with explicit **type**. Details in references.

| Reference | Purpose |
|-----------|---------|
| [test-type-guide.md](references/test-type-guide.md) | Decision tree + layer → type |
| [test-matrix-template.md](references/test-matrix-template.md) | Matrix format |
| [edge-cases-checklist.md](references/edge-cases-checklist.md) | Edge/negative cases |
| [example-test.md](references/example-test.md) | Unit + contract samples |
| [layer-test-examples.md](references/layer-test-examples.md) | Repository, IT, batch |
| [failure-triage.md](references/failure-triage.md) | Classify before fix |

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
5. Run `mvn -pl {module} -Dtest={TestClass} test`
6. Fail → [failure-triage.md](references/failure-triage.md) — **no blind prod fix**
7. Optional validate: `python scripts/validate_test_matrix.py cursor-docs/#{ticket}-test-matrix.md`
8. Chat summary → **STOP** for user before `@requirement-verification`

## Hard stops

| Condition | Action |
|-----------|--------|
| No plan/spec/behavior | Ask expected I/O |
| Q&A treo bullet | Matrix row blocked |
| Payroll new hospital | Payroll test guide |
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
|--------|-------|
| [validate_test_matrix.py](scripts/validate_test_matrix.py) | Check matrix columns before sign-off |
