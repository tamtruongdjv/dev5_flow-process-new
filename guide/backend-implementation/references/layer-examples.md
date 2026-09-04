# Layer implementation examples

Illustrative patterns — **match existing file style** in target module.

## Proto (add optional field)

```protobuf
message ListRequestsRequest {
  string office_id = 1;
  ProcessStatus process_status = 2; // new — next available number
}
```

Remind user: regenerate autogen / sync protobuf dependency before domain compile.

## Domain service

```java
public List<AttendanceRequest> listByStatus(@NonNull final String officeId,
                                            @Nullable final RequestStatus status) {
    if (StringUtils.isBlank(officeId)) {
        throw new IllegalArgumentException("officeId required");
    }
    return customAttendanceRepository.findByOfficeIdAndStatus(
        officeId, status, Constants.MongoFields.ID, Constants.MongoFields.STATUS);
}
```

## Custom repository (projection + constants)

```java
Query query = new Query(Criteria.where(Constants.MongoFields.OFFICE_ID).is(officeId));
if (status != null) {
    query.addCriteria(Criteria.where(Constants.MongoFields.STATUS).is(status));
}
query.fields().include(Constants.MongoFields.ID).include(Constants.MongoFields.STATUS);
return mongoTemplate.find(query, AttendanceRequest.class);
```

## gRPC server (delegate only)

```java
@Override
public void listRequests(ListRequestsRequest request, StreamObserver<ListRequestsResponse> observer) {
    try {
        ListRequestsResponse response = attendanceQueryService.listRequests(request);
        observer.onNext(response);
        observer.onCompleted();
    } catch (IllegalArgumentException e) {
        observer.onError(Status.INVALID_ARGUMENT.withDescription(e.getMessage()).asRuntimeException());
    }
}
```

## API gateway (direct gRPC map)

```java
@GetMapping("/requests")
public ResponseEntity<?> list(@RequestParam String officeId,
                              @RequestParam(required = false) String processStatus) {
    ListRequestsRequest.Builder b = ListRequestsRequest.newBuilder()
        .setOfficeId(Strings.nvl(officeId));
    if (StringUtils.isNotBlank(processStatus)) {
        b.setProcessStatus(mapStatus(processStatus));
    }
    return ResponseEntity.ok(attendanceService.listRequests(b.build()));
}
```

## Out of scope — do not add

```java
// ❌ Drive-by format / unrelated refactor
import static java.util.stream.Collectors.*;

// ❌ Hardcoded Mongo field
criteria.and("officeId").is(officeId);
```
