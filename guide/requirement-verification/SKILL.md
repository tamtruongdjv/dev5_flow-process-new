---
name: requirement-verification
description: >-
  Traces in-scope REQ to Code, Test, Evidence after @backend-test. Maps DoD items, detects
  scope drift, validates matrix with script. Use for requirement verification, đối chiếu REQ,
  traceability matrix, verify OK, REQ gap, Partial status, scope creep check, before @self-review.
  Requires explicit verify OK — never infer from test pass or green mvn alone.
---

# Requirement Verification

Gate before `@self-review`. Output: matrix + DoD N/M + drift + **`verify OK`**.

| Reference | When to read |
|-----------|--------------|
| [evidence-gathering.md](references/evidence-gathering.md) | Step 1 — grep cites |
| [verification-template.md](references/verification-template.md) | Write artifact |
| [status-rules.md](references/status-rules.md) | ✅ ⚠️ ❌ ⏸ |
| [dod-mapping.md](references/dod-mapping.md) | Step 2 — DoD rows |
| [example-verification.md](references/example-verification.md) | Happy path chat |
| [gap-waive-examples.md](references/gap-waive-examples.md) | Block / waive |
| [full-ticket-example.md](references/full-ticket-example.md) | End-to-end |

## Inputs

| Parameter | Required | Source |
|-----------|----------|--------|
| Ticket id | Yes | `#257031` |
| Plan path | Yes | §1 In/Out, §2, DoD |
| Test matrix | Yes | §7 or `*-test-matrix.md` |
| Changed files | Yes | Implement/test chat or git |
| `--strict` | Optional | Block ⚠️ Partial on High REQ |

## Quick start

1. Gather evidence → [evidence-gathering.md](references/evidence-gathering.md)
2. Fill matrix → [verification-template.md](references/verification-template.md)
3. Status per row → [status-rules.md](references/status-rules.md)
4. DoD → [dod-mapping.md](references/dod-mapping.md)
5. Drift → `check_scope_drift.py` (backend-implementation scripts)
6. Write `cursor-docs/#{ticket}-req-verification.md` if >3 REQs
7. `python scripts/validate_traceability.py {artifact}`
8. Chat → [example-verification.md](references/example-verification.md) or [gap-waive-examples.md](references/gap-waive-examples.md)
9. **STOP** — `verify OK` only after 0 ❌ Gap (or explicit `waive gap …`)

## Quality gate

```
- [ ] Every in-scope bullet → matrix row + cites
- [ ] DoD N/M with pending items named
- [ ] Scope drift filled (script or manual)
- [ ] validate_traceability.py pass (if artifact)
- [ ] User verify OK — not inferred
```

## Anti-patterns

Skip multi-REQ · ✅ without cites · verify OK with ❌ on High · ignore drift list

## Integration

| When | Next |
|------|------|
| `verify OK` | `@self-review` |
| Gaps | `@backend-test` / `@backend-implementation` → re-run |

## Scripts

| Script | Purpose |
|--------|---------|
| [validate_traceability.py](scripts/validate_traceability.py) | Matrix columns + Covered cites |
| [check_scope_drift.py](../backend-implementation/scripts/check_scope_drift.py) | Shared drift check |
