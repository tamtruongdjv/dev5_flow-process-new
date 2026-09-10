# Backend test — troubleshooting

Use when `mvn test` fails before triage, or module/framework choice is unclear.

## Golden rule

**Match sibling tests** in the same package — JUnit version, runner, assertion library, mock style. Do not introduce JUnit 5 in a JUnit 4 module (or vice versa) without team agreement.

| Signal in sibling tests | Use |
|-------------------------|-----|
| `@RunWith(MockitoJUnitRunner.class)` | JUnit 4 + Mockito |
| `@ExtendWith(MockitoExtension.class)` | JUnit 5 + Mockito |
| `AssertJ` `assertThat` | Prefer over bare JUnit asserts |
| `@SpringBootTest` present in module | Integration tests OK |
| No `@SpringBootTest` anywhere | Unit + mocks only — do not add IT |

## Common failures

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Cannot find symbol `*Grpc`, `*Request`, `*Response` | Proto not generated | `mvn -pl protobuf install` or `-am` from dependent module |
| `package jp.drjoy.core.autogen.grpc does not exist` | Wrong build order | `mvn -pl protobuf,service-attendance -am test` |
| Wrong module / 0 tests run | Bad `-pl` or class name | Grep `*Test.java` in target module; use simple class name in `-Dtest=` |
| `No tests were executed` | Typo in `-Dtest=` or test not public | Check class/method names; `@Test` present |
| Surefire fork / OOM | Large suite | `-DforkCount=0` (local only) or run single class |
| Mongo / Redis connection refused | Real DB in unit test | Mock repository; use `@DataMongo` only if module already does |
| Flaky pass on re-run | Time/order dependency | Fixed `Date` via helper; no shared mutable `@Before` state |
| Test passes locally, fails CI | Profile/env diff | Check `application-test.yml`; avoid machine-specific paths |

## Module selection

| Changed file location | `-pl` target |
|---------------------|--------------|
| `service-attendance/src/...` | `service-attendance` |
| `service-web-front/src/...` | `service-web-front` |
| `service-batch/src/...` | `service-batch` |
| Proto + domain same ticket | `mvn -pl protobuf,{domain} -am …` |

## Run commands

```bash
# Single class (most common)
mvn -pl service-attendance -Dtest=FooServiceTest test

# Multiple classes
mvn -pl service-attendance -Dtest=FooServiceTest,BarRepositoryTest test

# Build deps + test (proto tickets)
mvn -pl service-attendance -am -Dtest=FooServiceTest test

# Package-qualified (when duplicate simple names)
mvn -pl service-attendance -Dtest=jp.drjoy.backend.attendance.service.FooServiceTest test
```

## When to escalate (ask user)

- Module has zero existing tests — confirm greenfield test strategy
- Need embedded Mongo / Testcontainers but module never used them
- Failure on **unchanged** test in `main` — classify **Existing bug** ([failure-triage.md](failure-triage.md))
- Payroll fixture missing — route to [payroll-test-routing.md](payroll-test-routing.md)

## Anti-patterns

- `mvn test` at repo root without `-pl` (slow, wrong module)
- Adding `@SpringBootTest` to "make it pass" in a pure unit module
- Skipping `protobuf install` when only domain tests were requested
- Deleting failing test instead of triage
