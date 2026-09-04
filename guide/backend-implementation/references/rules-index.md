# Backend rules index — read on demand

Load **only** rules matching change type. Paths relative to `.cursor/rules/`.

## Always (every implementation)

| Rule | When |
|------|------|
| [backend-coding-convention.mdc](../../../rules/backend-coding-convention.mdc) | Null safety, constants, NPE checklist, Mongo patterns |
| [architecture-grpc-rules.mdc](../../../rules/architecture-grpc-rules.mdc) | Layer boundaries, proto → server → service → repo |

## By change type

| Change type | Read additionally |
|-------------|-------------------|
| Mongo query / repository | convention § Repository + [backend-best-practices-optional-pattern.mdc](../../../rules/backend-best-practices-optional-pattern.mdc) (projection) |
| Map / batch lookup / loop | [backend-best-practices-collections.mdc](../../../rules/backend-best-practices-collections.mdc) |
| Optional / Pattern / empty defaults | [backend-best-practices-optional-pattern.mdc](../../../rules/backend-best-practices-optional-pattern.mdc) |
| Date / enum compare | [backend-best-practices-enums-dates.mdc](../../../rules/backend-best-practices-enums-dates.mdc) |
| Cache / parallel / statement order | [backend-best-practices-performance.mdc](../../../rules/backend-best-practices-performance.mdc) |
| ObjectMapper / stream / executor | [backend-best-practices-resources.mdc](../../../rules/backend-best-practices-resources.mdc) |
| Overview / pitfall list | [backend-best-practices.mdc](../../../rules/backend-best-practices.mdc) — quick ref only |
| Batch job | [job-batch-rules.mdc](../../../rules/job-batch-rules.mdc) |
| Recovery job | [job-recovery-rules.mdc](../../../rules/job-recovery-rules.mdc) |
| Payroll new hospital | [guide-attendance-payroll-instruction-create-new-hospital.mdc](../../../rules/guide-attendance-payroll-instruction-create-new-hospital.mdc) |
| Payroll field / hospital | `@attendance-payroll-add-field` skill |
| Payroll steps | [guide-attendance-payroll-instruction-steps.mdc](../../../rules/guide-attendance-payroll-instruction-steps.mdc) |

## Layer order (mandatory sequence)

```
protobuf (if contract change)
  → lib-* (if shared API change)
  → service-{domain}: model → repository → service → rpc/server
  → service-{front}: request/response → service (gRPC client) → controller
  → service-batch / service-recovery (if job impact)
  → configuration (if yml change)
```

**Never:** business logic in gRPC server class, DB access in front service, hardcoded Mongo field names.

## Implementation checklist (per file touched)

```
- [ ] Constants for field names / magic strings
- [ ] Null checks before method chains (NPE checklist)
- [ ] CollectionUtils / Objects / Strings.nvl per convention
- [ ] Repository: officeId isolation + field projection
- [ ] Date range: DatesUtils + $lt next day (not $lte)
- [ ] toMap() duplicate key handler (old, new) -> new
- [ ] orElseGet() not orElse() when side effects
- [ ] Enum compare with ==
- [ ] gRPC strings mapped with Strings.nvl()
- [ ] JavaDoc on new public methods
- [ ] No debug prints / commented dead code
```

## Phase gate (from implementation plan)

Implement **one plan phase at a time**. After each phase:

1. Tick plan checkboxes for completed items only.
2. Do not start next phase if current deliverable unmet.
3. If proto changed → remind user regenerate / sync autogen before domain compile.

## Risk → extra gate

| Risk | Before merge |
|------|----------------|
| Critical (payroll) | `@attendance-payroll-add-field` checklist or payroll guide tests |
| High (proto/batch/grant) | `@code-impact-analysis` report reviewed |
| Medium+ | grep callers of changed public method |
