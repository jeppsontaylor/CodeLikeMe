# Labs README

## Vision

The labs turn the curriculum from ideas into operating behavior. Each lab should
make participants produce a durable artifact that could guide real agent-first
work after the training: a repo audit, context budget, permission policy, OCAL
preview runbook, or impossible-project decomposition.

The labs should stay practical, bounded, and safe. They are not demos where an
agent is granted broad authority. They are controlled exercises that teach teams
to define ownership, proof, permissions, and stop conditions before asking an
agent to move fast.

## What These Labs Are

- Participant-facing exercises.
- Designed for live workshops.
- Built to produce receipts and reusable team artifacts.
- Grounded in the package's proof-first and least-privilege model.
- Safe to run against sanitized repos, training branches, or disposable
  sandboxes.

## What These Labs Are Not

- Not production implementation instructions.
- Not a replacement for a security audit.
- Not vendor-specific certification.
- Not a permission slip to run broad autonomous agents.
- Not a place to include secrets, customer data, emails, or private survey
  content.

## Lab Inventory

| Lab | Vision | What It Is | What It Is Not | Improvement Guidance |
| --- | --- | --- | --- | --- |
| `lab_01_repo_audit.md` | Teach teams to see whether a repo is agent-ready. | A structured audit for read-first files, owner boundaries, proof lanes, generated zones, and risk scoring. | Not an automated scanner or full conformance report. | Add examples of strong/weak evidence, but keep the output focused on top repair gaps. |
| `lab_02_context_token_budget.md` | Treat context as an engineering budget. | A worksheet for deciding what to include, retrieve later, summarize, or exclude. | Not a generic token-saving tip sheet. | Add task-specific budget examples for common repo work. Keep secret exclusion explicit. |
| `lab_03_tool_permissions.md` | Make least privilege operational. | A permission-design lab for read, edit, shell, git, MCP, network, secrets, and workers. | Not a universal security policy. | Update tool surfaces as Codex/OpenCode/Hermes/Claude/Cursor change. Preserve deny-by-default for risky actions. |
| `lab_04_ocal_daemon_design.md` | Teach long-running autonomy without losing host control. | A preview-only OCAL design lab with budgets, stop conditions, permissions, fan-out, and incubator policy. | Not an executable daemon script. | Never add a live arming sentinel. Add richer inert examples only when visibly non-executable. |
| `lab_05_impossible_project_map_reduce.md` | Convert ambiguous huge work into disjoint agent packets. | A map-reduce decomposition lab with invariants, unknowns, packets, reducer, and concurrency risks. | Not a promise that every project can be parallelized. | Add sample packet patterns and reducer rejection examples. Keep write-scope disjointness central. |

## Editing Rules for Future Agents

- Keep labs action-oriented. Participants should write, decide, or produce an
  artifact every few minutes.
- Preserve stop conditions and safety notes.
- Avoid long background exposition; put conceptual material in syllabi or
  source notes.
- Do not add live OCAL arming examples.
- Do not add commands that mutate production resources.
- If a lab mentions a tool feature that may change, verify current official
  docs before updating.

## Validation Expectations

After editing labs, run from `expert_developer/`:

```sh
rtk rg -n "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" labs
rtk rg -n "OCAL_ARM[[:space:]]+RUN_FOREVER" labs
```

Expected: no output.

Also skim each changed lab for:

- Clear goal
- Inputs
- Ordered steps
- Output
- Done criteria
- Safety constraints

