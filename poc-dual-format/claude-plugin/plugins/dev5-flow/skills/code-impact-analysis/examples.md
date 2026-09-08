# Impact Analysis Examples

All reports must use [report-template.md](report-template.md) and pass the **Report quality gate** in [SKILL.md](SKILL.md).

**Golden (full files — prefer reading these):**

| File | Pattern taught |
|------|----------------|
| `cursor-docs/#257031-at0074-grant-auto-leave-year7-impact-investigation.md` | Job + Case 1/2 beyond-max |
| `cursor-docs/yakumo-payroll-spec-update-impact-investigation.md` | Spec vs Workspace, multi-column payroll |

---

## Example 1 — Rename gRPC RPC method

**User request:** "Điều tra ảnh hưởng nếu đổi `getStaffMonthData` thành `fetchStaffMonthData` trong attendance proto"

**Playbook:** [playbooks/proto.md](playbooks/proto.md)

**Investigation:**

1. Locate RPC in `protobuf/proto/attendance*.proto`
2. Grep `getStaffMonthData` + `AttendanceServiceGrpc` workspace-wide
3. Map servers + clients (front, batch, other domains)
4. Check REST wrappers

**Output file:** `cursor-docs/attendance-getStaffMonthData-rename-impact-investigation.md`

**Report excerpt (template-aligned):**

```markdown
# Điều tra phạm vi ảnh hưởng — Rename getStaffMonthData RPC

| Mục | Nội dung |
|-----|----------|
| Ticket | — |
| Screen / Module | Attendance timesheet |
| Repo chính | protobuf, service-attendance, service-web-front, service-batch |
| Loại thay đổi | proto |
| Risk | High |
| Ngày phân tích | 2026-06-16 |
| Branch | — |

## Bối cảnh
RPC `getStaffMonthData` trong attendance.proto; server tại service-attendance; clients tại web-front + batch.

## Phạm vi đã xác nhận
| In-scope | Out-of-scope |
|----------|--------------|
| Proto rename + all Java stubs | Mobile native (nếu không gọi REST này) |

## Logic hiện tại vs spec mới
| Tình huống | Hiện tại | Spec mới |
|------------|----------|----------|
| RPC name | getStaffMonthData | fetchStaffMonthData |

## Giải pháp đề xuất
Dual RPC period: add `fetchStaffMonthData`, deprecate old, then remove.

## File cần sửa
| File | Thay đổi |
|------|----------|
| attendance.proto | Rename / dual RPC |
| *GrpcServer / stubs | Regenerate + call sites |

## Unit tests cần thêm
- **Regression:** old clients still work during dual period
- **New:** fetchStaffMonthData happy path

## Không cần sửa
- Mongo schema — không đổi

## 3. Phạm vi ảnh hưởng
### API bị ảnh hưởng
| Type | API | 備考 |
|------|-----|------|
| gRPC | AttendanceService.getStaffMonthData | Breaking rename |

### Chức năng liên quan
| Chức năng | Ghi chú test |
|-----------|--------------|
| Timesheet month load | Smoke AT0001 after dual deploy |

### Job / Batch / Recovery
| JobType | JobName | Logic |
|---------|---------|-------|
| Batch | (payroll/export jobs calling RPC) | Update stub |
```

---

## Example 2 — Change MongoDB field in entity

**User request:** "Impact of renaming `officeUserId` to `staffId` in `Requests` collection"

**Output file:** `cursor-docs/requests-officeUserId-rename-impact-investigation.md`

**Report excerpt:**

```markdown
# Điều tra phạm vi ảnh hưởng — Rename Requests.officeUserId → staffId

| Mục | Nội dung |
|-----|----------|
| Risk | High |
| Loại thay đổi | data |
| Repo chính | service-attendance, service-batch |

## Phạm vi đã xác nhận
| In-scope | Out-of-scope |
|----------|--------------|
| Entity, Criteria, indexes, batch export | FE field rename nếu REST vẫn expose officeUserId |

## Logic hiện tại vs spec mới
| Tình huống | Hiện tại | Spec mới |
|------------|----------|----------|
| Mongo field | officeUserId | staffId |

**Confirmed:** Criteria + MongoFields usages (cite file:line).  
**Possible:** string-built queries / aggregation — mark Possible if not fully grepped.

## Giải pháp đề xuất
Migration dual-read → dual-write → cutover; reserve old field.

## 3. Phạm vi ảnh hưởng
### DB / Collection
| Collection | Ghi chú |
|------------|---------|
| requests | Migration + index rebuild |
```

---

## Example 3 — Private method refactor (low risk)

**User request:** "Refactor `calculateOvertime` in AttendancePayrollService — any impact?"

**Output file:** `cursor-docs/attendance-calculateOvertime-refactor-impact-investigation.md`

```markdown
# Điều tra phạm vi ảnh hưởng — Refactor calculateOvertime

| Mục | Nội dung |
|-----|----------|
| Risk | Low |
| Loại thay đổi | service |
| Repo chính | service-attendance |

## Phạm vi đã xác nhận
Private method; 2 internal call sites only. Cross-repo: not found.

## Không cần sửa
- Proto / front / batch — not found in workspace

## Unit tests cần thêm
- **Regression:** AttendancePayrollServiceTest.testCalculateOvertime_*

## 3. Phạm vi ảnh hưởng
### API bị ảnh hưởng
| Type | API | 備考 |
|------|-----|------|
| — | — | Không có |
```

---

## Example 4 — Shared lib utility change

**User request:** "Thay đổi signature `DatesUtils.atStartOfDay` — ảnh hưởng?"

**Output file:** `cursor-docs/datesutils-atStartOfDay-signature-impact-investigation.md`

```markdown
# Điều tra phạm vi ảnh hưởng — DatesUtils.atStartOfDay signature

| Mục | Nội dung |
|-----|----------|
| Risk | High |
| Loại thay đổi | lib |
| Repo chính | lib-common-utils + consumers |

## Logic hiện tại vs spec mới
| Tình huống | Hiện tại | Spec mới |
|------------|----------|----------|
| Signature | atStartOfDay(Date) | {new signature} |

## File cần sửa
| File | Thay đổi |
|------|----------|
| DatesUtils.java | Signature / overload |
| Consumers (N call sites) | Compile fix |

## Giải pháp đề xuất
Prefer overload (backward compatible) then deprecate; or single release train bump.

## 3. Phạm vi ảnh hưởng
### Chức năng liên quan
| Chức năng | Ghi chú test |
|-----------|--------------|
| Date-range queries / payroll | Spot-check attendance + batch |
```

---

## Example 5 — Spec vs Workspace (payroll multi-column)

**User request:** Yakumo update 7 columns (Hiện tại / Update table)

**Playbook:** [playbooks/payroll-hospital.md](playbooks/payroll-hospital.md)  
**Golden full report:** `cursor-docs/yakumo-payroll-spec-update-impact-investigation.md`

**Required table shape:**

```markdown
| # | Cột | Spec 「Hiện tại」 | Workspace code | Cần sửa? |
|---|-----|-------------------|----------------|----------|
| 1 | 25/100 | Trục 24h | makeOvertimeHours25Yakumo — three-day axis | Có |
| 3 | オンコール内 | Other 00030 | Allowance 00016 + pay unit 回 | Đã khớp / Verify |
```

**Chat reply shape:**

```markdown
**Risk: Critical** — Yakumo payroll column logic + export.

- 25/100 + 欠勤: need code
- オンコール / 手当①②: workspace may already match Update
- Export/template ops for rename + new column

Full report: `cursor-docs/yakumo-payroll-spec-update-impact-investigation.md`
```

---

## Example 6 — Chat reply after writing file

```markdown
**Risk: Medium** — Job106 beyond-max grant days (Case 2).

- Scope: service-batch GrantTypeService only
- Case 1 unchanged; Case 2 grants 6年 value at 7年, 8年, …
- Tests: GrantTypeServiceTest beyond-max (5 methods)

Full report: `cursor-docs/#257031-at0074-grant-auto-leave-year7-impact-investigation.md`
```
