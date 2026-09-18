# Test Matrix — #230948 Overlap 休暇 ↔ その他

| Mục | Nội dung |
|-----|----------|
| Ticket | #230948 |
| Source plan | `cursor-docs/230948-overlap-dayoff-other-implementation-plan.md` |
| Test classes | `DayOffRequestServiceOverlap230948Test`, `RequestSettingServiceOverlap230948Test` |
| Framework | JUnit 5 + Mockito |

## Matrix

| ID | REQ | Scenario | Type | Expected | Test method | Status |
|----|-----|----------|------|----------|-------------|--------|
| T3 | 2, 3 | Create その他 (flag ON) overlap 休暇 | Unit | `AT0024_E021` | `validateOtherRequestOverlapWithDayOff_overlap_returnsE021` | pending |
| T4 | 2 | Create その他 (flag ON) non-overlap | Unit | success | `validateOtherRequestOverlapWithDayOff_noOverlap_returnsNull` | pending |
| T5 | 2 | Create その他 (flag OFF) overlap | Unit | skip validation | `validateListDayOffRequest_flagOff_skipsOverlapValidation` | pending |
| T6 | 3 | Create 休暇 overlap その他 (flag ON) | Unit | `AT0024_E021` | `validateDayOffOverlapWithFlaggedOther_overlap_returnsE021` | pending |
| T7 | 2 | Create その他 (flag ON) missing time | Unit | `AT0024_E063` | `validateOtherRequestTimeRequiredForOverlap_allDay_returnsE063` | pending |
| T8 | 3, 4 | Approve 休暇 overlap その他 (flag ON) | Unit | `AT0022_E046` | `findOverlapOnApprove_dayOffVsFlaggedOther_returnsCrossType` | pending |
| T9 | 3, 4 | Approve その他 (flag ON) overlap 休暇 | Unit | `AT0022_E046` | `findOverlapOnApprove_flaggedOtherVsDayOff_returnsCrossType` | pending |
| T10 | 3 | Approve flag OFF overlap | Unit | no block | `findOverlapOnApprove_flagOff_returnsNone` | pending |
| R1 | 3, 4 | Approve leave-leave overlap unchanged | Regression | `AT0022_E016` | `findOverlapOnApprove_dayOffVsDayOff_returnsSameType` | pending |

## Run

```bash
mvn -pl service-attendance -Dtest=DayOffRequestServiceOverlap230948Test,RequestSettingServiceOverlap230948Test test
```
