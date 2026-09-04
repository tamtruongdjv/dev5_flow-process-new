# Change type → rules routing

Pick **one row** per phase, then load rules from [rules-index.md](rules-index.md) (max 3 files).

| Change signal (plan §2) | Layers to touch | Extra skill / rule | Impact gate |
|-------------------------|-----------------|-------------------|-------------|
| New proto field/RPC | protobuf → domain → front | `@code-impact-analysis` proto playbook | **Required** |
| Mongo query / field | domain repository | projection + collections rules | If field rename: **Required** |
| Service logic only | domain service | coding convention | Plan risk High+ → impact |
| REST param → gRPC | web-front only | architecture gRPC client | Medium |
| Batch Job047/… | service-batch | job-batch-rules | **Required** |
| Recovery job | service-recovery | job-recovery-rules | **Required** |
| Payroll column (existing hospital) | 8-layer pipeline | `@attendance-payroll-add-field` | **Required** |
| Verify-only REQ | tests only | skip implement — `@backend-test` regression | Low |

## Phase order (default)

```
1 Proto (if any) → 2 Domain → 3 Front → 4 Batch → 5 Tests
```

Skip empty layers. Do not start Phase N+1 until Phase N deliverable met ([phase-example.md](phase-example.md)).

## Time saver

| Without skill | With skill |
|---------------|------------|
| Load all `.mdc` rules (~15 files) | Load ≤3 via routing table |
| Implement multiple phases at once | One phase → clear chat handoff |
| Miss proto before domain compile | Layer order enforced |

## Customization

| User says | Route |
|-----------|-------|
| `phase 1 only` | Proto/domain per plan Phase 1 header |
| `skip front — BE only` | Stop after domain; note FE out of session |
| `hotfix private method` | Single file scope; may waive impact with reason |
