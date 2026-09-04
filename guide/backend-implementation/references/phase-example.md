# Phase completion — example

Sample output after **Phase 1 — Domain** for ticket #257031 (filter `処理状態`).

## Scope lock (start of session)

```
Ticket: #257031
Phase: 1 — Domain query
In scope: REQ-1 only (REQ-2 verify-only → Phase 3)
Files: AttendanceQueryService.java, CustomAttendanceRepositoryImpl.java
Gate: plan approved + impact acknowledged (chat)
```

## Changes (illustrative)

**`AttendanceQueryService.java`** — add status filter parameter; validate officeId; map enum to Mongo criteria.

**`CustomAttendanceRepositoryImpl.java`** — extend query with `Constants.MongoFields.STATUS` projection preserved.

## Phase completion chat (copy this shape)

```markdown
**Phase 1 done** — gRPC list API accepts `処理状態` filter; repository query updated.
- Changed: `AttendanceQueryService.java`, `CustomAttendanceRepositoryImpl.java`
- Rules applied: projection, Constants.MongoFields, CollectionUtils.isEmpty, DatesUtils N/A
- Verify: stub gRPC request with status=DONE returns subset (manual or `@backend-test` next)
- Next: Phase 2 (web-front) or `@backend-test` for Phase 1 service methods
```

## Anti-pattern caught in review

```java
// ❌ Out of scope — drive-by refactor
public void unrelatedHelper() { ... }

// ✅ Stay in phase deliverable only
criteria.and(Constants.MongoFields.STATUS).is(statusFilter);
```

## Gate before Phase 2

- [ ] Plan Phase 1 checkboxes `[x]`
- [ ] No files outside plan §6 for this phase
- [ ] ReadLints clean on touched files
