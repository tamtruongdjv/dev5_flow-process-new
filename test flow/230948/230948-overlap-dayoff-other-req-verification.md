# Requirement Verification — #230948

| Mục | Nội dung |
|-----|----------|
| Ticket | #230948 |
| Plan | `cursor-docs/230948-overlap-dayoff-other-implementation-plan.md` |
| Test matrix | `cursor-docs/230948-overlap-dayoff-other-test-matrix.md` |
| Verified | 2026-09-16 |
| Verifier | Pending user **`verify OK`** |

---

## Traceability matrix

| REQ | Update bullet (delta) | Code evidence | Test ID / method | Status | Note |
|-----|----------------------|---------------|------------------|--------|------|
| REQ-1 | Proto `ATReasonRemark.not_allow_overlap_with_day_off = 12` | `protobuf/proto/attendance.proto:8732` | — | ⚠️ Partial | No T1/T2 |
| REQ-1 | Proto CSV import field = 28 | `attendance.proto:12952` | — | ⚠️ Partial | No T2 |
| REQ-1 | Domain `RequestReasons.notAllowOverlapWithDayOff` | `RequestReasons.java:70` | — | ⚠️ Partial | Default false via boolean |
| REQ-1 | GET remark expose field | `RequestSettingService.java:7054` | — | ⚠️ Partial | |
| REQ-1 | PUT remark persist field | `RequestSettingService.java:7107`, `applyReasonRemarkFields` | — | ⚠️ Partial | |
| REQ-1 | Web-front DTO + GET mapping | `ReasonRemark.java:19`, `AttendanceService.java:10484` | — | ⚠️ Partial | |
| REQ-1 | Web-front PUT mapping | `AttendanceService.java:10505` | — | ⚠️ Partial | |
| REQ-1 | CSV export column 休暇申請と重複時申請不可 | `RequestSettingsCsvWriterService.java:463,485,497` | — | ⚠️ Partial | |
| REQ-1 | CSV import + repo allowlist | `DayOffImportRow.java:43`, `RequestReasonsRepositoryImpl.java:83` | — | ⚠️ Partial | |
| REQ-1 | Copy-by-job-type parity | `CopyRequestSettingsRemarkService.java:132` | — | ⚠️ Partial | |
| REQ-2 | Flag ON → require Start/End (RC_OTHER create) | `DayOffRequestService.java:1577-1579`, `validateOtherRequestTimeRequiredForOverlap` | T7 (skip) | ⚠️ Partial | `AT0024_E063` |
| REQ-2 | Flag ON → overlap その他 vs 休暇 (create) | `DayOffRequestService.java:1586-1589`, `validateOtherRequestOverlapWithDayOff` | T3,T4,T5 (skip) | ⚠️ Partial | `AT0024_E021` |
| REQ-2 | Flag OFF → skip overlap check | `DayOffRequestService.java:1576` | T5 (skip) | ⚠️ Partial | Spec cases 3, 5 |
| REQ-3 | Create 休暇 vs flagged その他 (bidirectional) | `DayOffRequestService.java:1932-1933`, `validateDayOffOverlapWithFlaggedOther` | T6 (skip) | ⚠️ Partial | Spec case 4 |
| REQ-3 | Approve 休暇 vs flagged その他 | `RequestSettingService.java:10223-10337`, `findOverlapOnApprove` | T8,R1 (skip) | ⚠️ Partial | `AT0022_E046` / `E016` |
| REQ-3 | Approve flagged その他 vs 休暇 | `RequestSettingService.java:10343-10392`, `checkValidateFlaggedOtherRequestWhenApproved` | T9 (skip) | ⚠️ Partial | |
| REQ-3 | Approve flag OFF → no cross-type block | `shouldCompareOverlapOnApprove` / `isOtherRequestWithOverlapFlag` | T10 (skip) | ⚠️ Partial | |
| REQ-3 | Error routing create overlap | `AttendanceConstant.java:378` (`AT0024_E021`) | T3,T6 (skip) | ⚠️ Partial | |
| REQ-3 | Error routing approve cross-type | `AcceptOrRejectRequestInfo.java:162-165`, `AttendanceConstant.java:473` | T8,T9 (skip) | ⚠️ Partial | E046 not E045 |
| REQ-3 | Web-front approve message placeholder | `AttendanceConstants.java` `MSG_AT0022_E046` | — | ✅ Covered | BA JP final out of scope |
| REQ-3 | Web-front create message placeholder | `AttendanceConstants.java:310` (`AT0024_E021` code only) | — | ⚠️ Partial | No `MSG_AT0024_E021` yet — plan allows placeholder |

### Spec test matrix (requirement.md §5) → backend

| STT | Scenario | Code path | Status |
|-----|----------|-----------|--------|
| 1 | 休暇 exists → その他 overlap ON | Create `validateOtherRequestOverlapWithDayOff` → E021 | ⚠️ Partial (no green test) |
| 2 | Non-overlap ON | Same path, no error | ⚠️ Partial |
| 3 | Overlap flag OFF | Branch skip `isNotAllowOverlapWithDayOff()` | ⚠️ Partial |
| 4 | その他 exists → 休暇 overlap ON | `validateDayOffOverlapWithFlaggedOther` | ⚠️ Partial |
| 5 | Overlap flag OFF (reverse) | Filter flagged only | ⚠️ Partial |

---

## Definition of Done cross-check

| DoD item (plan §1) | Evidence | OK? |
|--------------------|----------|-----|
| Field persist/read AT0026 + CSV | Code cites above | ✅ Code |
| Create bidirectional overlap (AT0024) | `DayOffRequestService` cites | ✅ Code |
| Approve bidirectional overlap (AT0022) | `RequestSettingService` cites | ✅ Code |
| Flag ON → reject missing time | `AT0024_E063` | ✅ Code |
| Mọi REQ in-scope có ≥1 test | T1/T2 missing; T3–T10 written **not executed** (user skip) | ❌ Gap |
| `@backend-test` pass or triaged | User **skip test** | ⏸ Waived |
| `@requirement-verification` matrix | This file | ✅ |
| `@self-review` no Critical | Not run | — Pending |
| Không thay đổi ngoài In scope | Manual — changes align plan §6 | ✅ |

**DoD: 5/9 satisfied** (code complete; tests + self-review pending)

---

## Scope drift

| Check | Result |
|-------|--------|
| Files changed not in plan §6 | None identified — overlap tests + verification doc only additive |
| Work for Out-of-scope REQ | None — `web-drjoy` UI not touched |
| Extra error code fix | `findOverlapOnApprove` cast fix (Phase 4 bugfix) — in scope |

---

## Test execution status

| ID | Method | Status | Note |
|----|--------|--------|------|
| T1 | — | ❌ Gap | Not implemented |
| T2 | — | ❌ Gap | Not implemented |
| T3–T7 | `DayOffRequestServiceOverlap230948Test` | ⏸ skip | User skip; not run |
| T8–T10,R1 | `RequestSettingServiceOverlap230948Test` | ⏸ skip | User skip; not run |

**Blockers before merge:** `protobuf mvn install` + `service-attendance compile` (stale stubs reported locally).

---

## Chat closure

**Cannot auto-sign `verify OK`** — High REQ tests missing/skipped.

Options:
1. Reply **`waive gap: tests`** — accept code-only verification → proceed `@self-review`
2. Run tests + add T1/T2 → re-verify → **`verify OK`**
