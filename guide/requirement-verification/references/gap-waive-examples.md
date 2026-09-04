# Gap & waive — worked examples

## Example A — all covered (verify OK)

```markdown
**Requirement verification (#257031)**
| REQ | Status | Note |
|-----|--------|------|
| 1 | ✅ | T1–T3 + AttendanceQueryService.java:88 |
| 2 | ✅ | verify-only T4 regression |

DoD: 6/6 satisfied.
Scope drift: none

→ Reply **verify OK** to proceed to self-review.
```

## Example B — gap blocks (fix first)

```markdown
| REQ | Status | Note |
|-----|--------|------|
| 1 | ⚠️ Partial | T1 happy only — missing option `処理済み` (T2) |
| 2 | ❌ Gap | No regression test T4 |

DoD: 4/6 — blocked.
→ Return to `@backend-test` for T2, T4 before verify OK.
```

## Example C — user waives Low gap

User chat:

```text
waive gap REQ-1 edge empty list: Low — ship without T5
```

Agent updates matrix Note column, then:

```markdown
DoD: 5/6 (1 waived).
Scope drift: none
→ Reply **verify OK** if you accept waived item.
```

## Example D — scope drift found

```markdown
Scope drift:
- `BarUtils.java` changed — not in plan §6
- Recommend revert or add to plan In scope + re-approve

Do not **verify OK** until drift resolved or plan revised.
```

## Artifact path

Large tickets: `cursor-docs/#257031-req-verification.md` using [verification-template.md](verification-template.md).
