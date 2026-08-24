---

name: backend-dev-workflow

description: >-

  End-to-end DrJoy backend ticket workflow: requirements plan (Scope + DoD) → mandatory

  impact analysis (with plan revision loop) → implementation → @backend-test →

  requirement verification → self-review. Use when developing a full ticket,

  dev workflow, làm ticket từ REQ, ticket end-to-end, or orchestrating

  @requirements-to-implementation-plan with implement and test skills.

---



# Backend Dev Workflow



Orchestrates skills + commands for one Dev ticket. **Do not skip gates** unless user explicitly waives.



## Human gate protocol (all steps)



| Rule | Detail |

|------|--------|

| Explicit confirmation | AI **must not** infer approval from silence, partial progress, or test pass alone |

| Valid signals | `approve plan`, `acknowledge impact`, `verify OK`, `yes` (self-review), `waive …` with reason |

| Checklist | Mark `[x]` **only after** matching user message in chat |

| Waive | User must say **explicitly** — document in plan §0 or chat |



## Pipeline



```mermaid

flowchart TD

  A[0. Requirements] --> Q{Blocking questions?}

  Q -->|Yes| R[Clarify with user]

  R --> Q

  Q -->|No / waived| B{Plan approved?}

  B -->|No| A

  B -->|Yes| D[1. Impact analysis]

  D --> P{Scope/arch/behavior change?}

  P -->|Yes| A

  P -->|No| ACK{Impact acknowledged?}

  ACK -->|No| D

  ACK -->|Yes| E[2. Implement]

  E --> F[3. Backend test]

  F --> V[4. Req verification]

  V --> G[5. Self-review]

  G --> H{Critical issues?}

  H -->|Yes| E

  H -->|No| I[6. Done / PR]

```



## Step 0 — Plan from requirements



**Skill:** `@requirements-to-implementation-plan`



**Input:** `docs/tickets/{id}/requirements.md` or user path



**Sub-steps:**



1. Pre-flight + grep workspace

2. **Clarification gate** — hỏi user nếu chưa rõ / nghi ngờ

3. Write plan with **§1 In scope / Out of scope** + **Definition of Done** (mandatory)

4. Ask user **`approve plan`** (Scope + DoD included)
5. On approval, `@requirements-to-implementation-plan` pushes a copy of the plan into
   `dr-joy/dev5-flow-process` as `investigation.md` and notifies Tester — see that skill's
   §dev5-flow-process sync (added 2026-08-24). No extra action needed here.



**Gate:** Clarifications resolved/waived → plan written → user **`approve plan`**



**Skip if:** User provides approved plan path or says "implement only phase N"



Track in chat:



```

Workflow #{ticket}

- [ ] 0a Clarifications resolved/waived

- [ ] 0b Plan approved (Scope + DoD)

- [ ] 1 Impact acknowledged (or plan revised + re-approved)

- [ ] 2 Implement (phases …)

- [ ] 3 Backend test (triaged)

- [ ] 4 Requirement verification (verify OK)

- [ ] 5 Self-review

- [ ] 6 PR (optional)

```



## Step 1 — Impact analysis (mandatory)



**Skill:** `@code-impact-analysis`



**Always run** after plan approval and **before** first code phase.



| Plan signal | Depth hint |

|-------------|------------|

| Risk Critical or High | Full playbook + multi-repo search |

| Proto / RPC change | Proto playbook |

| Payroll / grant / batch | Domain playbook |

| Risk Low | Lightweight report — still write `cursor-docs/*.md` |



**Plan revision loop:** If impact reveals **scope / architecture / behavior** change vs approved plan → `@requirements-to-implementation-plan` revise → **`approve plan`** again → re-run impact if needed.



**Gate:** User **`acknowledge impact`** when plan still valid. **Do not implement** until this gate passes.



## Step 2 — Implement by phase



**Skill:** `@backend-implementation`



**Input:** Approved plan + current phase number



Loop until all plan phases checked:



1. Announce phase N scope — **stay within In scope**

2. Load rules via [backend-implementation/references/rules-index.md](../backend-implementation/references/rules-index.md)

3. Code minimal diff — no unrelated changes

4. Update plan checkboxes `[x]`

5. Optional: `@backend-test` per phase if deliverable is testable



**Specialized shortcuts:**



| Type | Skill |

|------|-------|

| Payroll column | `@attendance-payroll-add-field` |

| Batch job | job-batch-rules + implementation skill |



**Gate:** All in-scope phases marked done.



## Step 3 — Backend test



**Skill:** `@backend-test` (replaces `@backend-unit-tests`)



**Input:** Plan §7 + §1 DoD + changed classes



1. AI selects test types: Unit / Integration / Repository / Contract / Regression

2. Build matrix ([backend-test/references/test-matrix-template.md](../backend-test/references/test-matrix-template.md))

3. Run `mvn -Dtest=…`

4. On failure → **triage** (Code / Test / Environment / Existing bug / Flaky) before fix



**Gate:** Matrix complete; tests pass **or** failures triaged + user accepts gaps. **STOP** — do not auto-proceed to verification.



## Step 4 — Requirement verification



**Skill:** `@requirement-verification`



Trace each in-scope REQ: **Requirement → Code → Test → Evidence**.



**Gate:** User **`verify OK`** (or fixes gaps → re-run Step 2–3 → verification again).



## Step 5 — Self-review



**Command:** `@self-review`



1. Confirm target branch — **wait for user Yes**

2. `git fetch` + diff

3. Review: **Scope**, **DoD**, REQ traceability, convention, **Security**, **Performance**, **Regression**

4. Flag unrelated changes 🔴 Critical



**If Critical:** return to Step 2 — fix — re-run Steps 3–4 — Step 5 again.



**Gate:** Zero Critical **or** user accepts risk explicitly.



## Step 6 — Done (optional PR)



**Command:** `@create-pr` if user wants PR



Chat closure:



```markdown

**Workflow #{ticket} complete**

- Plan: `cursor-docs/…-implementation-plan.md` (Scope + DoD)

- Tests: {types, classes}, pass / triaged

- Verification: verify OK

- Self-review: no Critical (or accepted)

- Next: `@create-pr` / manual QA

```



## Modes



| User says | Start at |

|-----------|----------|

| Full ticket from requirements | Step 0 |

| Plan already approved | Step 1 unless impact report exists |

| Implement phase 2 only | Step 1 if no impact report, else Step 2 |

| Write tests only | Step 3 |

| Verify requirements | Step 4 |

| Review my changes | Step 5 |

| `@backend-dev-workflow #257031` | Step 0 |



## Turn discipline



- One **workflow step** per user turn unless user says **"run full workflow"**.

- Within a step, multiple internal operations OK (read files, grep, write artifact) — **stop at next human gate**.

- Do not dump plan + impact + verification + full diff in one message.

- After each step: update checklist + prompt next gate explicitly.



## Anti-patterns



- Implement before **`approve plan`**

- **`acknowledge impact`** or **`verify OK`** without user saying so

- Write plan while blocking clarification questions remain open

- Skip impact analysis

- Skip requirement verification ("tests passed is enough")

- Skip test failure triage — blind-fix production code

- Unrelated changes not in In scope

- Mix unrelated tickets in one workflow



## Skill & command map



| Step | Invoke |

|------|--------|

| 0 | `@requirements-to-implementation-plan` |

| 1 | `@code-impact-analysis` |

| 2 | `@backend-implementation` · `@attendance-payroll-add-field` |

| 3 | `@backend-test` |

| 4 | `@requirement-verification` |

| 5 | `@self-review` |

| 6 | `@create-pr` |



## Resources



| Need | Location |

|------|----------|

| Requirements contract | [requirements-to-implementation-plan/references/requirements-output-spec.md](../requirements-to-implementation-plan/references/requirements-output-spec.md) |

| Plan template (Scope + DoD) | [requirements-to-implementation-plan/references/plan-template.md](../requirements-to-implementation-plan/references/plan-template.md) |

| Rules routing | [backend-implementation/references/rules-index.md](../backend-implementation/references/rules-index.md) |

| Test matrix | [backend-test/references/test-matrix-template.md](../backend-test/references/test-matrix-template.md) |

| Self-review | [commands/self-review.md](../../commands/self-review.md) |

