# Layer-specific test examples

Supplement [example-test.md](example-test.md).

## Repository (MongoTemplate mock)

```java
@Test
public void testFindByOfficeIdAndStatus_whenDone_returnsProjectedFields() {
    Query captor = new Query();
    when(mongoTemplate.find(any(Query.class), eq(AttendanceRequest.class)))
        .thenReturn(Collections.singletonList(new AttendanceRequest()));

    List<AttendanceRequest> result = repository.findByOfficeIdAndStatus(OFFICE_ID, DONE);

    assertEquals(1, result.size());
    verify(mongoTemplate).find(queryCaptor.capture(), eq(AttendanceRequest.class));
    // assert criteria contains STATUS if project uses explicit assert
}
```

## Integration (only if module already uses @SpringBootTest)

```java
@RunWith(SpringRunner.class)
@SpringBootTest(classes = AttendanceApplication.class)
public class AttendanceQueryServiceIT {
    @Autowired
    private AttendanceQueryService service;

    /** T5 / REQ-1: Integration — service + repository wiring */
    @Test
    public void testListByStatus_integration_smoke() {
        // use test profile + embedded/fixture data per module convention
    }
}
```

## Batch JobRunner

```java
@Test
public void testExecute_whenEmptyInput_completesWithZeroCount() {
    when(targetLoader.load()).thenReturn(Collections.emptyList());

    jobRunner.execute(mockContext);

    verify(metrics).recordProcessed(0);
}
```

## Payroll fixture (pointer)

Follow [guide-attendance-payroll-instruction-tests.mdc](../../../rules/guide-attendance-payroll-instruction-tests.mdc) — assert export map keys and numeric values, do not copy other hospital wholesale.
