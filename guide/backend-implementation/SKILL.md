---
name: backend-implementation
description: >-
  Implements approved DrJoy backend changes phase-by-phase — gRPC, Mongo, batch, payroll —
  following .cursor/rules with change-type routing. Requires approve plan + acknowledge impact.
  Use for implement REQ, code phase, viết code backend, proto domain web-front, minimal diff,
  scope lock, phase deliverable, after @requirements-to-implementation-plan and @code-impact-analysis.
  Not for plan-only, review-only, or skip-gate coding.
---

# Backend Implementation

**Gates:** `approve plan` + `acknowledge impact` (or waive). **One phase per session.** In scope only.

| Reference | When to read |
|-----------|--------------|
| [change-type-routing.md](references/change-type-routing.md) | Start — pick layer + rules |
| [rules-index.md](references/rules-index.md) | Load ≤3 rule files |
| [layer-examples.md](references/layer-examples.md) | While coding |
| [input-output.md](references/input-output.md) | Gates + chat contract |
| [phase-example.md](references/phase-example.md) | End of phase |
| [full-ticket-example.md](references/full-ticket-example.md) | Multi-phase pattern |
| [troubleshooting.md](references/troubleshooting.md) | Blocked / drift / lint |

## Inputs

| Parameter | Required | Example |
|-----------|----------|---------|
| `--plan` / plan path | Yes* | `cursor-docs/#257031-…-plan.md` |
| Phase N | Yes | `implement phase 2` |
| REQs this session | From §1 In scope | REQ-1 |
| `approve plan` | Yes | Chat |
| `acknowledge impact` | Yes** | Chat |
| Waive | Optional | `waive impact: …` |

\*Explicit file list + behavior if no plan — document in chat.  
\**Waive allowed for Low private-method tickets with reason.

## Quick start

1. `python scripts/validate_phase_readiness.py --plan {plan} [--phase N]`
2. Gates → [input-output.md](references/input-output.md)
3. Route change type → [change-type-routing.md](references/change-type-routing.md)
4. Scope lock §1 + §6 + phase deliverable
5. Code → [layer-examples.md](references/layer-examples.md); ReadLints
6. `python scripts/check_scope_drift.py --plan {plan}` (before review prep)
7. Chat → [phase-example.md](references/phase-example.md)

## Phase gate

```
- [ ] validate_phase_readiness.py OK
- [ ] Phase checklist done
- [ ] No unrelated files
- [ ] ReadLints clean
- [ ] Plan [x] updated
```

## Hard stops

No `approve plan` · no impact ack (when required) · file ∉ §6 · Q&A treo · plan-only → see [troubleshooting.md](references/troubleshooting.md).

## Integration

| After | Next |
|-------|------|
| Testable phase | `@backend-test` |
| All phases | dev-workflow 3–5 |
| Payroll | `@attendance-payroll-add-field` |

## Scripts

| Script | Purpose |
|--------|---------|
| [validate_phase_readiness.py](scripts/validate_phase_readiness.py) | Plan has scope/DoD/phase before code |
| [check_scope_drift.py](scripts/check_scope_drift.py) | git diff vs plan §6 |
