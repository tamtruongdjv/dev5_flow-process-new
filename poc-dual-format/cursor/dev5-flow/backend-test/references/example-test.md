# Backend test — code example

Match **existing** test style in target module. Below: JUnit 4 + Mockito (typical DrJoy service).

## Service unit test (REQ-1 / T1, T3)

```java
@RunWith(MockitoJUnitRunner.class)
public class AttendanceQueryServiceTest {

    @InjectMocks
    private AttendanceQueryService attendanceQueryService;

    @Mock
    private CustomAttendanceRepository customAttendanceRepository;

    private static final String OFFICE_ID = "office-001";

    /**
     * T1 / REQ-1: Option {@code すべて} — returns full list for office.
     */
    @Test
    public void testListRequests_whenStatusAll_returnsAllRecords() {
        // given
        List<AttendanceRequest> requests = Lists.newArrayList(buildRequest("r1"), buildRequest("r2"));
        when(customAttendanceRepository.findByOfficeIdAndStatus(eq(OFFICE_ID), isNull()))
            .thenReturn(requests);

        // when
        List<AttendanceRequest> result = attendanceQueryService.listByStatus(OFFICE_ID, null);

        // then
        assertEquals(2, result.size());
        verify(customAttendanceRepository, times(1)).findByOfficeIdAndStatus(OFFICE_ID, null);
    }

    /**
     * T3 / REQ-1: Null officeId — validation error.
     */
    @Test
    public void testListRequests_whenOfficeIdNull_throwsIllegalArgumentException() {
        assertThrows(IllegalArgumentException.class,
            () -> attendanceQueryService.listByStatus(null, RequestStatus.DONE));
    }

    private AttendanceRequest buildRequest(String id) {
        AttendanceRequest r = new AttendanceRequest();
        r.setId(id);
        return r;
    }
}
```

## Regression test (REQ-2 verify-only / T4)

```java
/**
 * T4 / REQ-2: Export path unchanged when filter not applied — regression.
 */
@Test
public void testExport_whenNoFilter_behaviorUnchangedFromBaseline() {
    // given baseline fixture from existing test helper
    // when / then — assert row count and columns match pre-change snapshot
}
```

## Contract test sketch (proto field added)

When RPC message shape changes, add **Contract** row in matrix:

```java
@Test
public void testListRequestsGrpc_mapsStatusFilterToProto() {
    ListRequestsRequest request = ListRequestsRequest.newBuilder()
        .setOfficeId(OFFICE_ID)
        .setProcessStatus(ProcessStatus.DONE)
        .build();
    assertEquals(ProcessStatus.DONE, request.getProcessStatus());
}
```

## Failure triage example (chat)

```markdown
| Test | Classification | Action |
|------|----------------|--------|
| testListRequests_whenStatusDone_returnsSubset | Code defect | Fix filter enum mapping |
| testExport_legacy | Existing bug | Ask user — out of ticket scope |
```
