# Evidence gathering — REQ → Code → Test

Automate cites where possible; **verify** paths exist in workspace before marking ✅.

## Code evidence (grep)

| Need | Command / pattern |
|------|-------------------|
| Class changed | `rg "class FooService" service-attendance/` |
| Method added | `rg "listByStatus" service-attendance/` |
| Proto field | `rg "process_status" protobuf/` |
| Line cite | Read file → `FooService.java:88` |

**Accept:** `path/to/File.java:line` or `ClassName#methodName`  
**Reject:** vague "in attendance service"

## Test evidence

| Need | Source |
|------|--------|
| Matrix T-id | Plan §7 or `cursor-docs/#*-test-matrix.md` |
| Method name | `rg "@Test" -A2 FooServiceTest` |
| REQ in JavaDoc | `rg "REQ-1" **/*Test.java` |

**Accept:** `T2 AttendanceQueryServiceTest#testListRequests_whenStatusDone_…`  
**Reject:** "tests exist"

## Verify-only REQ

| Code column | Test column |
|-------------|-------------|
| `— (verify-only)` | Regression T-id required |

Grep production file — confirm **no diff** vs base or only comment/import unrelated.

## Scope drift (git)

```bash
git diff --name-only origin/dev-jackfruit
```

Compare basenames to plan §6 table. Or reuse:

```bash
python ../backend-implementation/scripts/check_scope_drift.py --plan cursor-docs/#257031-…-plan.md
```

## Bullet-level granularity

One matrix row per **Update bullet cấp 1**; cấp 2 options may share row if same code path, separate rows if separate test data required (plan §7).

## Time saver

| Manual | With guide |
|--------|------------|
| ~30 min hunting files | ~10 min: grep + matrix fill |
| Miss untested option | Matrix forces per-bullet row |
