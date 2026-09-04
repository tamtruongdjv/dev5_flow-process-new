# Input / output contract

## Required inputs

| Input | Required | Source |
|-------|----------|--------|
| Plan path | Yes* | `cursor-docs/#{ticket}-*-implementation-plan.md` |
| Phase number | Yes | User chat or plan Phase section |
| `approve plan` | Yes | Chat gate (unless user waives) |
| `acknowledge impact` | Yes** | Chat gate for proto/payroll/batch/High+ risk |

\*User may give explicit file/method scope instead — document in chat.  
\**Low-risk single private method: user may waive impact in chat.

## Optional inputs

| Input | Effect |
|-------|--------|
| `#257031 phase 2 only` | Scope lock to Phase 2 deliverable |
| `@attendance-payroll-add-field` | Route payroll column work |
| Waive string | `waive impact: …` with reason in chat |

## Pre-flight scripts

```bash
python scripts/validate_phase_readiness.py --plan cursor-docs/#257031-…-plan.md --phase 1
python scripts/check_scope_drift.py --plan cursor-docs/#257031-…-plan.md
```

| Exit 0 | Proceed |
| Exit 1 | Fix plan / scope before code or verify OK |
| Exit 2 | Missing file or git — report to user |

## Output (mandatory chat shape)

See [phase-example.md](phase-example.md). Minimum fields:

```markdown
**Phase {N} done** — {one-line deliverable}
- Changed: {files}
- Rules applied: {2-3 tags}
- In scope REQs: {ids}
- Next: Phase {N+1} | `@backend-test`
```

## Error outputs (stop — do not code)

```markdown
**Blocked — missing gate**
- Plan: {path or missing}
- Missing: `approve plan` | `acknowledge impact`
→ Run `@requirements-to-implementation-plan` or `@code-impact-analysis` first.
```

```markdown
**Blocked — scope creep risk**
- Requested change touches {file} not in plan §6
→ Revise plan or confirm In scope with user.
```
