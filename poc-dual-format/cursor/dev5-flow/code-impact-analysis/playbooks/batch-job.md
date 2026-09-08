# Playbook — Batch / recovery job

Use when ticket touches `service-batch`, `service-recovery`, Job runners, grant auto leave, scheduled exports, or one-off migration scripts.

**Risk floor:** High for grant/payroll side effects; Medium for logging-only / dry-run.

## Typical flow

```
JobNNNRunner / scheduled entry
  → *Service.execute(officeId) or OfficeTask
  → Domain helper (GrantTypeService, export, migration)
  → gRPC to service-{domain} and/or Mongo write
```

## Extra checklist

```
Batch playbook:
- [ ] 1. Entry: Job*Runner / @Scheduled / recovery command
- [ ] 2. Service orchestration (per-office loop, error handling)
- [ ] 3. Core business method (cite file:line)
- [ ] 4. Related GrantType / Year / Month paths — what is OUT of scope
- [ ] 5. gRPC calls to domain services
- [ ] 6. Mongo writes / side effects (idempotent? partial failure?)
- [ ] 7. K8s cron / configuration — schedule change? (usually No)
- [ ] 8. Unit tests for new case + regression for old case
- [ ] 9. Recovery / re-run strategy if BA needs historical recalc
```

## Report must include

- Mermaid: Job → Service → Factory/core method → side effect  
- Case table (e.g. Case 1 keep / Case 2 new) when spec has milestones  
- Explicit **Không cần sửa** for UI setting screens if they only store config  
- Job row under `## 3. Phạm vi ảnh hưởng` → Job / Batch / Recovery  

## Search hints

```
rg "Job106|GrantAutoLeave|extends.*Job" --glob "*.java" service-batch service-recovery
rg "@Scheduled" --glob "*.java" service-batch
rg "grantAutoLeave|findInGrantedDayInfos" --glob "*.java"
```

## Blind spots

- UI AT00xx only persists settings — grant **days** computed in batch  
- `YearGrantTypeService` may share names but **not** same method — verify inheritance  
- Closing-day / workedMonthsNumberCeil vs floor for MONTH grants  
- Cron config unchanged ≠ no business impact  

## Golden reference

`cursor-docs/#257031-at0074-grant-auto-leave-year7-impact-investigation.md`
