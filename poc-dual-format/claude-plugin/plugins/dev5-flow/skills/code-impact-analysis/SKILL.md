---
name: code-impact-analysis
description: >-
  Investigates blast radius and downstream/upstream impact of a code change across
  DrJoy microservices. Writes impact report to cursor-docs/*.md using report-template.md
  (DEV sheet format). Use when the user asks to investigate code impact, impact analysis,
  blast radius, affected services, điều tra ảnh hưởng, phạm vi ảnh hưởng, trước khi code,
  ai bị ảnh hưởng, trace callers, impact investigation, or before refactoring proto/API/shared libs.
---

# Code Impact Analysis

**Investigate first; do not write code until the user approves the report** (unless analysis-only).

## Quick start

1. Clarify target (symbol / file / RPC / field / collection).
2. Classify **change type** → Read **at most one** matching playbook.
3. Search (mandate below) → Spec vs Workspace if user gave Hiện tại/Update.
4. Pass **quality gate** → Write `cursor-docs/*.md` from [report-template.md](report-template.md).
5. Chat: Risk + ≤5 bullets + file path.

## Token budget (mandatory)

- Read **1 playbook** max (0 if Low/private, same-class only).
- Read [report-template.md](report-template.md) once before Write; skip [examples.md](examples.md) unless format unclear.
- Prefer Grep over subagents; max **3** `explore` subagents if multi-repo unknown.
- **Stop** when: definition + callers + tests + batch/recovery grep (empty OK) + evidence cites → Write MD.
- Incomplete workspace root → mark *not searchable*; never conclude "no impact" from one repo.
- Chat ≤ Risk + 5 bullets + path — no full report dump.

## Change types

| Type | Start | Risk floor hint | Playbook (Read if match) |
|------|-------|-----------------|--------------------------|
| Proto / gRPC | `protobuf/proto/` | High if break | [playbooks/proto.md](playbooks/proto.md) |
| Shared lib | `lib-*` + pom | High if API change | — → [reference.md](reference.md) |
| Domain service | `service-{domain}` | Medium+ | — |
| Payroll hospital | `*DayWorkingTimeCalculator`, export | **Critical** | [playbooks/payroll-hospital.md](playbooks/payroll-hospital.md) |
| API gateway | `service-*-front` | Low–Med | — |
| Entity / Mongo | `@Document` | High if rename | — → [reference.md](reference.md) |
| Batch / recovery | `service-batch`, `service-recovery` | High if grant/pay | [playbooks/batch-job.md](playbooks/batch-job.md) |
| Config | `configuration/`, yml | Medium+ | — |

## Search mandate

```
protobuf → lib-* → service-{domain} → service-{front}
                              ↘ service-batch / service-recovery
```

1. Multi-repo search; record **Searched / Found** or *not found in workspace*.
2. Always grep **batch + recovery** (empty OK — state it).
3. Proto: map **server** + **client** before finish.
4. Classify hits: Caller / Callee / Test-only.
5. Detail grep patterns → [reference.md](reference.md) (only if stuck).

## Spec vs Workspace (if user gave Hiện tại / Update)

| # | Rule | Spec 「Hiện tại」 | Workspace (`file:line`) | Cần sửa? |
|---|------|-------------------|-------------------------|----------|
| n | … | … | … | **Có** / **Đã khớp** / **Verify** |

Do not assume 「Hiện tại」 == branch. Mark **Confirmed** vs **Possible**.

## Risk floor (do not downgrade)

| Signals | Floor |
|---------|-------|
| payroll, lương, DayWorkingTime*, MonthPayroll, hospital CSV | **Critical** |
| grant leave, 有給, AT0074 | **High** |
| Proto delete/rename field/RPC; Mongo field rename | **High** |
| auth, token, PII, salary | **Critical** |

Critical → mention rollback 1 line in giải pháp.

## Quality gate (before Write)

```
- [ ] Metadata: Ticket|—, Screen, Repo, Loại, Risk, Ngày
- [ ] Risk ≥ floor
- [ ] Bối cảnh (links) · Phạm vi In/Out · Logic vs spec OR Spec vs Workspace
- [ ] Giải pháp (pseudo only) · File table · Tests · Không sửa (or Không có)
- [ ] ## 3. Phạm vi ảnh hưởng (API / Chức năng / Job / DB)
- [ ] Claims: cite | not found | Possible
```

Empty section → `—` / `Không có`. Template + naming → [report-template.md](report-template.md). Excel paste → [sheet-mapping.md](sheet-mapping.md).

**Output path:** `cursor-docs/#257031-{slug}-impact-investigation.md` (or `{slug}-impact-investigation.md`).

**Chat shape:**

```markdown
**Risk: {Level}** — {1-line why}.
- {finding}
- …
Full report: `cursor-docs/{file}.md`

→ Reply **acknowledge impact** to proceed to implement, or **revise plan** if scope/architecture/behavior must change.
```

## Plan revision trigger (dev-workflow)

If impact findings change **scope**, **architecture**, or **expected behavior** vs approved plan:

1. **STOP** — do not start `@backend-implementation`.
2. List deltas vs plan §1 In scope / §2 REQ mapping / phases.
3. Invoke `@requirements-to-implementation-plan` to **revise plan** (note `Rev N` in plan metadata).
4. Re-run clarification gate if new blocking questions appear.
5. Wait for user **`approve plan`** again before continuing impact or implement.

| Impact signal | Typical action |
|---------------|----------------|
| New service/repo caller not in plan | Revise plan §6 + phase |
| Proto breaking change | Revise phases + deploy order |
| Batch/recovery side effect | Add phase + Out of scope check |
| Payroll field affects other hospitals | Revise scope + Critical risk |

**Gate:** User **`acknowledge impact`** when plan still valid, OR **`approve plan`** after revision.

**AI must not** self-acknowledge impact or mark plan re-approved without explicit user words.

## dev5-flow-process sync (new — added 2026-08-24)

**Only after** `acknowledge impact` passes (not on a report that still triggers plan revision) —
push this report into repo `dr-joy/dev5-flow-process` as the ticket's `investigation.md` (Dev's
investigation hand-off to Tester), and notify Tester. Does not change where the report itself
lives (`cursor-docs/{file}.md` stays canonical). Run once per ticket, on the impact report that
actually gets acknowledged — not on an earlier revised/superseded report.

```powershell
${CLAUDE_PLUGIN_ROOT}/skills/dev5-flow-scaffold/scripts/ensure-ticket-folder.ps1 -TicketId {id} -AutoCreate
${CLAUDE_PLUGIN_ROOT}/skills/dev5-flow-scaffold/scripts/write-ticket-output.ps1 `
    -TicketId {id} -FileName investigation.md -ContentPath cursor-docs/{file}.md
${CLAUDE_PLUGIN_ROOT}/skills/dev5-flow-scaffold/scripts/notify-next-step.ps1 `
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

## Anti-patterns

- One-repo "no impact"; skip batch/recovery; code before approve; treat 「Hiện tại」 as code; omit headings; dump full MD in chat.

## Resources (progressive)

| Need | Read |
|------|------|
| Template | [report-template.md](report-template.md) |
| Grep / deploy / blind spots | [reference.md](reference.md) |
| Format examples / golden | [examples.md](examples.md) |
| Sheet mapping | [sheet-mapping.md](sheet-mapping.md) |
