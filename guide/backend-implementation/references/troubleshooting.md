# Troubleshooting — implementation blockers

## Gate failures

| Symptom | Cause | Fix |
|---------|-------|-----|
| User asks code, no plan in chat | Missing Step 0 | `@requirements-to-implementation-plan` |
| Proto compile error after field add | Autogen not rebuilt | User runs protobuf build; implement domain after |
| "File not in plan §6" | Scope creep | Revise plan or revert file |
| Impact not acknowledged | Step 1 skipped | `@code-impact-analysis` → `acknowledge impact` |

## Code quality (ReadLints / review)

| Symptom | Likely fix |
|---------|------------|
| NPE on chain | Null-check intermediate ([coding convention](../../../rules/backend-coding-convention.mdc)) |
| Hardcoded `"officeId"` | Use `Constants.MongoFields.OFFICE_ID` |
| Logic in `*GrpcServer` | Move to `service.*` |
| Query in loop | Batch + Map lookup |

## Scope drift script

```bash
python scripts/check_scope_drift.py --plan cursor-docs/#257031-…-implementation-plan.md
python scripts/check_scope_drift.py --plan … --base origin/dev-jackfruit
```

| Exit | Meaning |
|------|---------|
| 0 | Changed files match plan references |
| 1 | DRIFT — list in chat; fix before self-review |
| 2 | Plan missing or git error |

## Safety

- Do **not** `--no-verify` or skip hooks unless user explicitly requests.
- Do **not** edit unrelated modules to "fix build" — note in chat, ask user.
