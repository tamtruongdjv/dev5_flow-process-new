---
name: requirements-to-implementation-plan
description: >-
  Reads Dr.JOY ticket requirements.md (BA output spec), asks clarification questions
  when unclear, then produces a phased implementation plan with REQ mapping, code
  investigation hints, and test matrix. Use when the user asks to create an implementation
  plan from requirements.md, spec .md, ticket requirements, kế hoạch triển khai, plan from REQ,
  đọc requirements sinh plan, or references requirements-output-spec.md / drjoy-ticket-requirements output.
---

# Requirements → Implementation Plan

**Plan first; do not write production code until the user approves the plan** (unless plan-only).

Structural contract: [references/requirements-output-spec.md](references/requirements-output-spec.md)  
Output template: [references/plan-template.md](references/plan-template.md)  
Parsing rules: [references/parsing-reference.md](references/parsing-reference.md)  
Worked example: [references/examples.md](references/examples.md)

## Quick start

1. Resolve input path (`docs/tickets/{id}/requirements.md` or user path).
2. Read contract §1–§8 — run **pre-flight** ([references/parsing-reference.md](references/parsing-reference.md)).
3. List **all** `*.md` in ticket folder; read linked `docs/specs/*.md` / Reference URLs when §7 H1 or §8.
4. Parse every REQ → map Update bullets to tasks (skip Tham khảo / Q&A treo).
5. Grep workspace: `AT\d{4}`, `<code>` tokens, key services ([references/parsing-reference.md](references/parsing-reference.md)).
6. **Clarification gate** — list open questions; **STOP** if blocking until user answers or waives.
7. Write `cursor-docs/#{ticket}-{slug}-implementation-plan.md` from [references/plan-template.md](references/plan-template.md).
8. Chat: Risk + ≤5 bullets + file path → ask **approve plan**.

## Token budget

- Read `references/requirements-output-spec.md` once per session.
- Read `references/plan-template.md` once before Write; skim [references/examples.md](references/examples.md) if format unclear.
- Prefer Grep over subagents; max **2** `explore` subagents if multi-repo screen unknown.
- **Stop** when: all REQs mapped + open questions asked (blocking resolved/waived) + at least one code cite per in-scope REQ (or mark TBD) → Write MD.
- Chat ≤ Risk + 5 bullets + path — no full plan dump.

## Pre-flight gate (mandatory)

| Check | If true |
|-------|---------|
| `## BA-ONLY` present | Warn **Draft** — plan only approved bullets; list Q&A blockers |
| `chờ chốt Q&A #N` in Update | §0 Blockers — no hard tasks/tests for that bullet |
| Title contains `給与連携開発` (not 修正/改修/追加) | **Payroll H1** — must read Reference spec; REQ alone insufficient |
| Title contains 修正/改修/追加 + 給与連携 | **Payroll H2** — REQ Update is primary; spec optional |
| Payroll direction unclear | Mark **cần xác nhận BA** — do not guess |
| `màn hình mới, chưa có` or link `docs/specs/at*.md` | Read spec file — REQ is entry point only |
| Files `1a-*.md` / `1b-*.md` exist | Merge into REQ mapping before finishing |

## Workflow

### Step 1 — Ingest

```
docs/tickets/{redmine_id}/
  requirements.md      ← always
  1a-*.md, 1b-*.md       ← optional detail for same REQ id
```

Extract per REQ: ID, Priority, Status, Notes, Date, screen `AT\d{4}`, Hiện tại / Update bullets, `<code>` tokens.

**Status handling:**

| Status | Plan action |
|--------|-------------|
| Approved / In Progress | Full task mapping from Update |
| Rejected / Deferred | Out of scope §1 |
| Notes "Không cần sửa code" | Verify-only row §0 + test confirm |

### Step 2 — Classify change

| Signal | Type | Extra skill |
|--------|------|-------------|
| New proto field/RPC | proto | `@code-impact-analysis` playbook proto |
| Payroll column/hospital | payroll | `@attendance-payroll-add-field` |
| Job047/Job106/… | batch | `@code-impact-analysis` playbook batch |
| New AT screen | new-screen | Read `docs/specs/at{NNNN}.md` |
| Filter/UI only | fe-api | web-front + attendance query |

### Step 3 — Code investigation (lightweight)

For each in-scope REQ:

1. Grep screen code `AT00xx` across workspace roots.
2. Grep each `<code>` label/key.
3. Fill **Logic hiện tại vs spec mới** — cite `file:line` or *not found in workspace*.
4. Do **not** treat requirements 「Hiện tại」 as guaranteed match to branch — mark Confirmed vs Possible.

Search order: `protobuf` → `lib-*` → `service-{domain}` → `service-*-front` → `service-batch` / `service-recovery`.

### Step 3.5 — Clarification gate (mandatory)

**After** pre-flight + grep — **before** phase plan and Write. Do not write the plan file while **blocking** questions remain unanswered.

Collect every point that is unclear, uncertain, or suspicious. Ask the user to confirm — do not guess.

**When to raise a question:**

| Signal | Severity | Example question |
|--------|----------|------------------|
| `chờ chốt Q&A #N`, `## BA-ONLY` | **Blocking** | "REQ-2 bullet X còn treo Q&A #1 — implement phần nào đã chốt?" |
| Payroll H1/H2 / direction unclear | **Blocking** | "Ticket payroll H1 — source of truth là Reference doc hay chỉ REQ?" |
| Spec 「Hiện tại」 vs grep **mismatch** | **Blocking** | "REQ nói chưa có filter; code đã có tại `X.java:42` — sửa theo spec hay giữ code?" |
| Verify-only vs implement ambiguous | **Blocking** | "REQ-3 Notes 'xác nhận hành vi' — chỉ test hay cần sửa code?" |
| Missing linked spec / `1a-*.md` | **Blocking** | "Thiếu `docs/specs/at0073.md` — chờ BA hay proceed với REQ only?" |
| Contradictory Update bullets | **Blocking** | "Bullet A vs B mâu thuẫn default — chọn option nào?" |
| Assumption affects logic / test data | **Non-blocking** | "Default dropdown = `すべて` — đúng không?" |
| Scope multi-repo / deploy order unclear | **Non-blocking** | "Deploy protobuf trước attendance — OK?" |
| Grep *not found* but REQ assumes exists | **Non-blocking** | "Không thấy `処理状態` trong workspace — tạo mới hay rename field khác?" |

**Chat shape (blocking step — do not Write plan yet):**

```markdown
**Cần xác nhận trước khi chốt plan (#{ticket})**

#### Blocking
1. [REQ-2] …
2. [Payroll H1] …

#### Non-blocking (có thể ghi Assumption nếu không trả lời)
1. …

→ Trả lời từng mục, hoặc `proceed with assumptions` (non-blocking only), hoặc `waive blocking: …` (ghi rủi ro).
```

**Rules:**

- Max **10** questions per turn (ưu tiên Blocking trước).
- **Blocking unanswered** → STOP — no plan file, no implement tasks for affected bullets.
- User `proceed with assumptions` → move non-blocking vào §0 Assumptions; blocking vẫn phải trả lời hoặc **explicit waive**.
- User answers → update §0 (resolved questions + assumptions); remove resolved items from Blockers.
- Copy final Q&A vào plan §0 **Open questions — resolved** (or **waived** with reason).

**Gate:** Zero unresolved **blocking** questions OR user **explicitly waives** each blocker (document in plan §0).

### Step 4 — Phase plan

Group tasks bottom-up:

1. Proto / shared models (if any)
2. Domain service + repository
3. API gateway / FE contract
4. FE (note if outside repo)
5. Batch/recovery (if grep hits)
6. Tests + verify-only REQs

Each phase: checklist `- [ ]`, deliverable, risk, dependency.

### Step 5 — Write output

**Path:** `cursor-docs/#{redmine_id}-{kebab-slug}-implementation-plan.md`

**Slug:** primary screen or feature (e.g. `at0073-filter-status`).

Fill every section in [plan-template.md](plan-template.md). Empty → `—` / `Không có`.

### Step 6 — Quality gate (before Write)

```
- [ ] Clarification gate passed — no unresolved blocking questions (or waived in §0)
- [ ] Metadata table complete (ticket, source, screens, type, handoff, risk)
- [ ] §0 Open questions (resolved/waived) + Assumptions + Blockers + verify-only REQs
- [ ] Every in-scope REQ in §2 mapping + at least one task bullet
- [ ] §1 In scope / Out of scope filled — every task traces to In scope or Out of scope
- [ ] Definition of Done filled (workflow minimum + ticket-specific items)
- [ ] Phases with deliverables
- [ ] Test matrix covers Update bullets (level-2 options → separate cases)
- [ ] No tasks for Q&A treo / Tham khảo bullets (unless user waived blocker)
- [ ] Risk ≥ floor (payroll = Critical)
- [ ] §9 checklist present
```

### Step 7 — Chat response shape

**If clarification gate not yet passed:** use Step 3.5 chat shape only — do not ask plan approval yet.

**After plan written:**

```markdown
**Risk: {Level}** — {1-line why}.
- {REQ count} REQs mapped; {N} open items resolved/waived in §0.
- Screens: AT00xx, …
- {1 key finding from grep}
- Payroll H1/H2/màn mới: {external spec read or warning}
Full plan: `cursor-docs/{file}.md`
```

Ask user to **explicitly approve plan** (Scope + DoD included) before implementation.

**Approval prompt (blocking):**

```markdown
Plan ready: `cursor-docs/{file}.md`
- In scope: {N} bullets · Out of scope: {M} bullets
- Definition of Done: {K} items

Reply **approve plan** to proceed to impact analysis (or list revisions).
```

**Gate:** User reply must explicitly approve — e.g. `approve plan`, `plan OK`, `yes proceed`. **Do not** treat silence or unrelated message as approval.

## dev5-flow-process sync (new — added 2026-08-24)

**Only after** the approval gate above passes (do not push an unapproved plan) — push the
approved plan into repo `dr-joy/dev5-flow-process` as this ticket's `investigation.md` (Dev
hand-off artifact for Tester), and notify Tester. Does not change where the plan itself lives
(`cursor-docs/{file}.md` stays canonical for `@backend-dev-workflow`/`@backend-implementation`).
Run once per ticket, right after the first `approve plan` — not on every later plan revision.

```powershell
~/.claude/skills/dev5-flow-scaffold/scripts/ensure-ticket-folder.ps1 -TicketId {id} -AutoCreate
~/.claude/skills/dev5-flow-scaffold/scripts/write-ticket-output.ps1 `
    -TicketId {id} -FileName investigation.md -ContentPath cursor-docs/{file}.md
~/.claude/skills/dev5-flow-scaffold/scripts/notify-next-step.ps1 `
    -TicketId {id} -CompletedRole Dev -FileName investigation.md `
    -RedmineUrl https://redmine.drjoy.jp/issues/{id} `
    -GithubFileUrl <link to the file just pushed by write-ticket-output.ps1>
```

`notify-next-step.ps1` only builds the content + POST TO rule (Tester in group Dev5, matched by
`TE` in `fullName`); Claude performs the actual `drjoy-group-mcp` call (check for an existing
article about this ticket first — comment if found, new post if not) and **always shows the
content to the user for approval in chat before posting** — see `dev5-flow-scaffold/SKILL.md`
§4 for the exact tool sequence. If the ticket has no valid sprint version in
`dev5-flow-process` yet, `ensure-ticket-folder.ps1` stops and asks for manual confirmation
instead of guessing.

## Integration

| Need | Action |
|------|--------|
| Full ticket pipeline after plan | `@backend-dev-workflow` (Steps 2–4) |
| Blast radius unclear (proto/payroll/batch) | `@code-impact-analysis` in workflow Step 1 |
| New payroll column existing hospital | `@attendance-payroll-add-field` in Phase notes |
| User only pasted requirements snippet | Parse inline; warn missing supplementary files |

## Anti-patterns

- Plan from `requirements.md` only when `1a-*.md` or linked spec exists.
- Treat all payroll tickets as overview-only (H2 has full Update).
- Treat all payroll as fully described in REQ (H1 needs attachment).
- Create implement tasks for `chờ chốt Q&A` or Tham khảo bullets.
- Assume 「Hiện tại」 == current git branch without grep.
- Write plan or map hard tasks while **blocking** clarification questions remain open.
- Guess payroll direction, default values, or spec-vs-code mismatch without asking.
- Dump full plan in chat.
- Start coding before user **`approve plan`** (unless user asked plan-only).
- Plan without In scope / Out of scope / Definition of Done sections.

## Resources

| Need | Read |
|------|------|
| Structural contract | [references/requirements-output-spec.md](references/requirements-output-spec.md) |
| Output format | [references/plan-template.md](references/plan-template.md) |
| Parse / grep / risk | [references/parsing-reference.md](references/parsing-reference.md) |
| Worked example | [references/examples.md](references/examples.md) |
| Example completed plan | `cursor-docs/AT0027-revoked-fund-leave-request-plan.md` (workspace) |
