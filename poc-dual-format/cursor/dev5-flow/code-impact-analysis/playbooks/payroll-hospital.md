# Playbook — Payroll hospital columns

Use when ticket touches hospital payroll columns: `*DayWorkingTimeCalculator`, `*MonthPayrollStrategy`, `*DataExport*Prepare`, `OfficePrefix.*`, timesheet export CSV, or user Spec Hiện tại/Update for 手当 / OT rates / 欠勤.

**Risk floor: Critical** (do not downgrade).

## Pipeline to trace (always)

```
Day calculator (makeXxx)
  → DayTimesData / ATTimeSheet*Row (proto)
  → AttendanceDisplayService → ATTimeSheetItem
  → Day export prepare (CSV day)
  → MonthPayrollStrategy aggregate + parseDataExport*
  → Month export prepare (CSV month)
  → Customize Template header (ops/DB — often out of Java)
```

## Extra checklist

```
Payroll playbook:
- [ ] 1. Identify OfficePrefix + calculator class
- [ ] 2. Per column: field name, makeXxx method, constants (reason codes)
- [ ] 3. Day mapping: DayTimesData / proto ATTimeSheet*Row
- [ ] 4. Display + ATTimeSheetItem export path
- [ ] 5. Month sum in *MonthPayrollStrategy.initDataHospital
- [ ] 6. Rounding: parseDataExport vs parseDataExportNotRounding vs convertMinutesToHmm
- [ ] 7. Spec vs Workspace table (mandatory if user gave Hiện tại/Update)
- [ ] 8. Unit tests in DayWorkingTime*ForPayrollTest (or hospital-specific)
- [ ] 9. Template/ops: rename column / new column — mark Possible if not in Java
- [ ] 10. Confirm other hospitals NOT in scope
```

## Spec vs Workspace (required)

| # | Column | Spec 「Hiện tại」 | Workspace (cite method) | Cần sửa? |
|---|--------|-------------------|-------------------------|----------|
| n | … | … | `makeXxx` / export | Có / Đã khớp / Verify |

- **Có** — calculator or export wrong vs Update  
- **Đã khớp** — code already matches Update; list verify/tests only  
- **Verify** — likely match; confirm branch/deploy or rounding format  

## Common blind spots

- Month field declared but **never summed** in `initDataHospital`
- Day proto field **commented out** while export prepare still has setter
- User 「Hiện tại」 = production Other codes; workspace already on Allowance codes
- Rounding only on **month** path while day path already exact minutes
- Customize Template labels — ops/Mongo template, not calculator

## Search hints

```
rg "OfficePrefix.YAKUMO|makeOvertimeHours|AllowanceType" --glob "*.java"
rg "parseDataExportNotRounding|parseDataExport" --glob "*MonthPayroll*"
rg "ATTimeSheetYakumoRow|YakumoDataExport" --glob "*.{java,proto}"
```

## Report must include

- Per-column status table  
- File list across calculator + month + export + tests (+ proto if leave/new field)  
- Tests: Regression + New + Edge (overlap, rounding, pay unit ≠ 回)  
- `## 3. Phạm vi ảnh hưởng`: export CSV day/month + timesheet if proto shown
