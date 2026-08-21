# DrJoy Impact Analysis Reference

Read this file **only when stuck** on search patterns, deploy order, or shared-lib/mongo details. Do not load on every run.

## Investigation steps (detail)

### 1 — Scope

Record target, planned change (rename/delete/signature/behavior/schema), and which workspace roots are searchable. One clarifying question if ambiguous.

### 2 — Direct definitions

- Java: class / method / constant
- Proto: `rpc`, `message`, field number
- Mongo: `@Document`, `Constants.MongoFields`
- Config: yaml/properties key

### 3 — In-repo references

Grep (exact) + semantic search for reflection/SpEL/string-built names:

| Search for | Patterns |
|------------|----------|
| Class | `ClassName`, `import ...ClassName` |
| Method | `methodName(`, `::methodName` |
| gRPC | `XxxGrpc`, `newBlockingStub`, `@GrpcClient` |
| Proto msgs | `XxxRequest`, `XxxResponse`, `.setField` |
| Mongo | field string, `Criteria`, `@Query` |
| REST | `@GetMapping`, `@PostMapping`, path |

### 4 — Cross-repo

Classify: **Caller** / **Callee** / **Test-only**. Check `pom.xml` for lib pins. Incomplete root → *not searchable*.

### 5–9 — By surface

- **Proto:** [playbooks/proto.md](playbooks/proto.md) — server + client + compatibility
- **REST:** Controller → front Service → stub → DTO paths
- **Jobs:** `@Scheduled`, `*Job`, listeners; [playbooks/batch-job.md](playbooks/batch-job.md)
- **Tests:** `*Test.java`, `*IT.java`, fixtures
- **Config/data:** feature flags, indexes, recovery scripts

### Spec vs Workspace

See SKILL.md. Payroll columns → [playbooks/payroll-hospital.md](playbooks/payroll-hospital.md).

---

## Repository layout

| Path | Role |
|------|------|
| `protobuf/proto/` | gRPC contracts — deploy first |
| `lib-*` | Shared Maven artifacts |
| `service-{domain}/` | Domain + gRPC server + Mongo |
| `service-*-front/` | REST gateway, gRPC clients |
| `service-batch/` / `service-recovery/` | Scheduled / migration |
| `configuration/` | Env templates |

## Layer flow

```
Client → service-*-front (REST) → gRPC → service-{domain} → MongoDB
service-batch → gRPC → service-{domain} → MongoDB
```

## High-signal grep

```bash
rg "XxxGrpc" --glob "*.java"
rg "@GrpcClient" -A2 --glob "*.java"
rg "newBlockingStub|newStub" --glob "*.java"
rg "XxxRequest|XxxResponse" --glob "*.java"
rg "@(Get|Post|Put|Delete|Patch)Mapping" -B1 -A3 --glob "*Controller.java"
rg "MongoFields\.FIELD_NAME|\"fieldName\"" --glob "*.java"
rg "@Scheduled|extends.*Job|Batch" --glob "*.java" service-batch service-recovery
rg "artifactId>lib-common-utils" --glob "pom.xml"
```

## Proto compatibility

| Change | OK? |
|--------|-----|
| Add optional field / new RPC | Usually yes |
| Rename field (same number) / change number/type | No |
| Delete field | Risky — reserve number |
| Delete/rename RPC | No — coordinate stubs |

## Shared lib checklist

1. `artifactId` in `lib-*/pom.xml`
2. `rg "artifactId>lib-xxx" pom.xml` workspace-wide
3. Grep public API in consumers
4. Version bump + same release train if breaking

## Mongo / entity checklist

1. `@Document` + field constants
2. Grep `Criteria`, `@Query`, aggregations, indexes
3. Proto/DTO mapping of same field
4. Batch export / recovery scripts
5. Dual-read migration plan if rename

## Blind spots

- Generated `jp.drjoy.core.autogen.grpc.*` — edit `.proto`
- MapStruct: grep mapper interface
- Inheritance / default interface methods / `enum.ordinal()`

## Deploy order (breaking)

```
1. protobuf → 2. lib-* → 3. domain servers → 4. clients + front → 5. batch/recovery → 6. remove deprecated
```

## Subagent usage

| Scenario | Action |
|----------|--------|
| Known symbol, 1–2 repos | Grep/Read only |
| Unknown callers, 3+ repos | ≤3 `explore` in parallel |
| Proto | explore protobuf + consumers |
| Batch side effects | explore batch + recovery |

## Playbooks

| Topic | File |
|-------|------|
| Proto | [playbooks/proto.md](playbooks/proto.md) |
| Payroll hospital | [playbooks/payroll-hospital.md](playbooks/payroll-hospital.md) |
| Batch / recovery | [playbooks/batch-job.md](playbooks/batch-job.md) |

## Related

- Laws / gate: [SKILL.md](SKILL.md)
- Template: [report-template.md](report-template.md)
- Examples: [examples.md](examples.md)
