# Failure triage protocol

**Mandatory before any production code change** when `@backend-test` run fails.

## Classification table

| Symptom | Classification | Next action | User confirm? |
|---------|----------------|-------------|---------------|
| Assertion on new/changed logic | **Code defect** | Fix production → re-run same `-Dtest=` | No |
| Expectation ≠ approved plan/spec | **Test defect** | Fix test → re-run | No |
| Mongo/Redis/port/DB unavailable | **Environment** | Mock or skip; document in chat | **Yes** if skipping |
| Fails on unchanged path / main also fails | **Existing bug** | Note; do not expand ticket scope | **Yes** before any prod fix |
| Passes on re-run alone | **Flaky test** | Fix test data/order; no prod change | **Yes** before prod change |
| Compilation / missing autogen proto | **Environment** | Regenerate protobuf / fix module dep | Ask user |

## Chat template (copy when any fail)

```markdown
**Test failure triage (#{ticket})**
| Test | Classification | Proposed action |
|------|----------------|-----------------|
| testFoo_whenBar | Code defect | Fix FooService.java L88 |
| testLegacyExport | Existing bug | Out of scope — confirm skip |

→ Proceed with fixes above? (Yes / adjust)
```

## Safety rules

- Do **not** change production for Environment / Existing / Flaky without user **Yes**.
- Do **not** delete failing tests to "make green" — reclassify or fix.
- Document triage in chat before `@requirement-verification`.

## Re-run command

```bash
mvn -pl {module} -Dtest={TestClass} test
# Multiple classes:
mvn -pl {module} -Dtest=FooTest,BarTest test
```
