# Full ticket example — 3 phases (#257031)

Filter `処理状態` on AT0073. Illustrates session boundaries.

## Session 1 — Phase 1 Domain

**Input:** plan `cursor-docs/#257031-at0073-filter-implementation-plan.md`, `phase 1`, gates OK.

**Output:**
```markdown
**Phase 1 done** — gRPC/domain accepts status filter.
- Changed: AttendanceQueryService.java, CustomAttendanceRepositoryImpl.java
- Rules applied: projection, Constants.MongoFields, no query in loop
- In scope REQs: REQ-1
- Next: Phase 2 (web-front) or `@backend-test` for service methods
```

## Session 2 — Phase 2 Web-front

**Output:**
```markdown
**Phase 2 done** — REST exposes `processStatus` param → gRPC.
- Changed: AttendanceController.java, AttendanceGatewayService.java
- In scope REQs: REQ-1
- Next: Phase 3 tests or `@backend-test`
```

## Session 3 — Blocked example

User asks add export column (REQ-2) not in current phase:

```markdown
**Blocked — scope creep risk**
- ExportService.java not in Phase 2 deliverable (plan Phase 3)
→ Confirm switch to Phase 3 or revise plan.
```

## Handoff to test

After last implement phase:
```markdown
All implement phases done (1–2). Ready for `@backend-test` with plan §7 matrix.
```
