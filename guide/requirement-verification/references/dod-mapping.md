# Definition of Done — evidence mapping

Cross-check each plan **DoD** checkbox (§1) to evidence type.

## Workflow minimum (from plan template)

| DoD item | Evidence source | Verified by |
|----------|-----------------|-------------|
| Mọi REQ in-scope có code | Traceability matrix Code column | This skill Step 1 |
| Mọi REQ in-scope có test | Matrix Test column / T-id | Step 1 + test matrix |
| `@requirement-verification` ✅ | User `verify OK` in chat | Step 5 gate |
| `@backend-test` pass / triaged | Test chat + matrix Status | Step 1 |
| Self-review no Critical | Pending — note in DoD table | `@self-review` Step 5 |
| No Out-of-scope changes | Scope drift section | Step 3 + drift script |

## Ticket-specific DoD (examples)

| DoD bullet (custom) | How to prove |
|-----------------------|--------------|
| CSV export column X | Code cite in export class + T-id asserting column key |
| Proto backward compatible | Contract test row + impact report ack |
| Batch Job047 updated | JobRunner cite + unit test row |

## DoD chat line

```markdown
DoD: 5/6 satisfied — pending: Self-review (Step 5).
```

## Block verify OK when

| Condition | Action |
|-----------|--------|
| DoD item "all REQ tested" but matrix ❌ | Fix tests first |
| DoD "no scope creep" but drift list non-empty | Revert or revise plan |
| DoD "impact ack" — check chat history | Not this skill's gate if missing — flag user |
