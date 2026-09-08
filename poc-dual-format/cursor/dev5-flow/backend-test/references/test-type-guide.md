# Test type selection guide

Use after reading changed classes from plan §6 or `@backend-implementation` chat summary.

## Decision tree

```
Proto/RPC field or RPC added/changed?
  yes → Contract (+ Unit for mappers/service)
  no ↓
Verify-only REQ (plan §0)?
  yes → Regression only
  no ↓
Batch JobRunner changed?
  yes → Unit branches; + Integration if @Job wiring / grant side effect
  no ↓
Custom MongoTemplate / complex Criteria?
  yes → Unit + Repository (if module uses @DataMongo pattern)
  no ↓
Only service method logic?
  yes → Unit (mock repos/gRPC clients)
  no ↓
REST gateway serialization / multi-bean flow?
  yes → Unit + optional Integration
```

## Full matrix

| Changed layer / signal | Primary types | When to add |
|------------------------|---------------|-------------|
| Service business logic | **Unit** | Always |
| Custom repository / MongoTemplate | **Unit** + **Repository** | Non-trivial query |
| gRPC server (thin delegate) | **Unit** (service) | **Contract** if proto changed |
| Proto / message shape | **Contract** + Unit | Breaking field/RPC |
| REST gateway | **Unit** + **Integration** | Serialization edges |
| Cross-service (same module) | **Integration** | Multiple beans |
| Verify-only REQ | **Regression** | Unchanged behavior |
| Batch JobRunner | **Unit** + **Integration** | Empty input, side effects |
| util/DatesUtils | **Unit** | Mandatory |
| Payroll hospital field | **Unit** + fixtures | Payroll test guide |

## Customization inputs

| Input | Effect |
|-------|--------|
| `{module}` | `mvn -pl {module}` target |
| `{TestClass}` | `-Dtest=` filter |
| Plan §7 only | Matrix rows pre-filled — extend, don't duplicate |
| `phase N only` | Test classes touched in phase N deliverable |

## Module → typical test path

| Module pattern | Glob |
|----------------|------|
| service-attendance | `src/test/java/**/{Class}Test.java` |
| service-web-front | same |
| service-batch | `**/Job*Test.java`, `**/*RunnerTest.java` |
