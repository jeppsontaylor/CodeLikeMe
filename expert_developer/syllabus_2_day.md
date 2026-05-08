# Agent-First Engineering: From Vibe Coding to Evidence-Carrying Velocity

## Objective

Train senior engineering teams to use coding agents at extreme speed while
preserving proof, security, reviewability, CI discipline, context control,
memory, release safety, and executive accountability.

The sprint teaches participants to treat agent-first delivery as an engineering
operating system: repo structure, tool permissions, proof lanes, memory,
evaluation, review, CI, and release controls are designed so agents can move
quickly without creating unverifiable software.

## Non-Goals

- This is not a prompting workshop.
- This is not a vendor-only tool demo.
- This does not require participants to adopt Jankurai, JeRyu, or OCAL in
  production.
- This does not arm long-running OCAL daemons in participant repos.
- This does not use production secrets or live customer data.

## Audience

- Staff, principal, and senior engineers
- Engineering managers and platform leads
- Security and infrastructure engineers
- AI engineering leads
- CTOs, VPs of Engineering, and technical founders joining the engineering
  sessions

## Completion Criteria

Each team leaves with:

- An agent-first repo baseline draft
- A risk register for agent work
- A token budget and context plan
- A tool permission matrix
- A proof lane map
- A merge witness template filled for one candidate change
- An OCAL preview runbook
- An impossible-project dossier and first disjoint work packets
- A 30-day execution plan

## Day 0 Prework

| Item | Output |
| --- | --- |
| Bring one real repo or representative internal repo | Repo readiness worksheet |
| Bring one impossible project candidate | Impossible project intake |
| Install or identify access to Codex, OpenCode, Hermes, Claude/Cursor if used | Tool access matrix |
| Identify CI, test, security, and release commands | Proof lane draft |
| Identify sensitive data, secrets, and regulated surfaces | Data safety checklist |
| Create a training branch or disposable sandbox | Safe lab target |

## Day 1 Theme

**Drink from the firehose: the agent-first engineering operating system.**

Day 1 converts agent enthusiasm into a disciplined software delivery model. The
core message is that code generation is cheap; trusted change is still earned
through ownership, context, proof, security, review, and release evidence.

## Day 1 Schedule

| Time | Module | Output |
| --- | --- | --- |
| 8:30-9:00 | AI engineering shift | Maturity scorecard |
| 9:00-10:15 | Anti-vibe-coding taxonomy | Agent risk register |
| 10:30-11:30 | Jankurai agent-first repo standard | Repo baseline draft |
| 11:30-12:15 | Context control, token reduction, memory | Token budget plan |
| 1:00-2:00 | Toolchain: Codex, OpenCode, Hermes, Claude/Cursor | Tool permission matrix |
| 2:00-2:45 | Hosted models, open-weight models, LLM servers | Model routing policy |
| 2:45-3:30 | Security, MCP, synthetic data, guardrails | Agent security policy |
| 3:45-4:30 | JeRyu, VTI, smart testing, Git/CI/release | Proof lane map |
| 4:30-5:15 | OCAL long-running agent governance | OCAL preview runbook |
| 5:15-5:45 | Practicum | Merge witness and Day 1 proof capsule |

## Day 1 Modules

### 8:30-9:00 - AI Engineering Shift

Teaching points:

- Agents change the cost curve for writing code, but not the obligation to
  prove software behavior.
- The new executive question is: can this team prove agent work safely?
- Agent-first companies treat repos, CI, security, release, memory, and
  learning loops as one operating system.

Exercise:

- Score the team from 0-5 on repo readiness, proof routing, security, review
  capacity, release readiness, context discipline, and agent tool governance.

Output:

- `templates/agent_first_repo_baseline.md` started.

### 9:00-10:15 - Anti-Vibe-Coding Taxonomy

Teaching points:

- Vibe coding is a failure class: ambiguous ownership, broad rewrites, skipped
  tests, generated drift, prompt injection, secret sprawl, false-green CI,
  release chaos, review debt, and orphaned behavior.
- Jankurai translates these risks into stable rule IDs, caps, proof lanes, and
  repair queues.
- The goal is not to slow agents down; the goal is to make wrong work fail
  early and locally.

Exercise:

- Audit one recent or imagined agent PR and classify risks into security,
  business truth, contracts, verification, context/setup, and maintainability.

Output:

- `templates/agent_risk_register.md` filled with top five team risks.

### 10:30-11:30 - Jankurai Agent-First Repo Standard

Teaching points:

- Root instructions route the agent; they do not replace machine-readable owner
  maps and test maps.
- Generated zones are source-controlled promises: do not hand-edit generated
  outputs.
- Proof lanes should be named and routed: fast, contract, database, web, e2e,
  security, observability, audit, release.
- Merge witnesses make changed paths, proof receipts, generated-zone touches,
  security findings, and release readiness reviewable.

Exercise:

- Draft a repo baseline with target owner map cells, test map lanes, generated
  zones, and hard stop conditions.

Output:

- Repo baseline draft.

### 11:30-12:15 - Context Control, Token Reduction, Memory

Teaching points:

- Context is an engineering surface. Short root instructions, targeted file
  reads, context packs, local receipts, and small files beat large pasted logs.
- Memory has capacity and security risk. Save stable facts and proven
  procedures; skip raw dumps and temporary session details.
- Procedural memory belongs in skills or repo instructions with review and
  permissions, not in unbounded chat history.

Exercise:

- Build a token budget for one common task: what the agent must read first,
  what can be retrieved later, what can be summarized, and what should be kept
  out of context.

Output:

- Token budget plan.

### 1:00-2:00 - Toolchain: Codex, OpenCode, Hermes, Claude/Cursor

Teaching points:

- Codex: coding work, multi-agent workflows, worktrees, skills, background
  automation, and PR-ready tasks.
- OpenCode: Build mode for development, Plan mode for restricted analysis,
  subagents, permissions, MCP tools, and skills.
- Hermes: bounded memory, session search, skills, messaging, MCP, and
  defense-in-depth security controls.
- Claude/Cursor: editor-integrated iteration and local developer ergonomics.
- Tool choice is less important than permissions, proof, and receipts.

Exercise:

- Define which tools can read, edit, run shell commands, access MCP, spawn
  workers, create branches, commit, push, and open PRs in each proof lane.

Output:

- Tool permission matrix.

### 2:00-2:45 - Hosted Models, Open-Weight Models, LLM Servers

Teaching points:

- Hosted frontier models are strong defaults for complex reasoning, code
  synthesis, and broad repo tasks.
- Open-weight models can be valuable for local/on-prem workloads, cost control,
  data residency, specialized routing, and offline experimentation.
- Model routing policy should consider task criticality, data sensitivity,
  latency, cost, context length, tool support, eval pass rate, and auditability.
- LLM servers and managed endpoints need the same evidence posture as other
  production services: versioning, rollback, evals, telemetry, and budgets.

Exercise:

- Create a model routing table for five task classes: repo audit, patch
  generation, code review, security analysis, and executive summarization.

Output:

- Model routing policy.

### 2:45-3:30 - Security, MCP, Synthetic Data, Guardrails

Teaching points:

- MCP is a tool and context interface, not a security boundary.
- Agent security starts with least privilege: scoped shell, edit, network,
  browser, secret, and MCP permissions.
- Guardrails should cover prompt injection, PII, schema validity, restricted
  topics, tool-call policy, and output handling.
- Synthetic data is useful for evals and demos, but it does not replace threat
  models or negative tests.

Exercise:

- Build a security policy for one agent workflow, including allowed tools,
  denied operations, secret handling, data policy, and evidence.

Output:

- Agent security policy.

### 3:45-4:30 - JeRyu, VTI, Smart Testing, Git/CI/Release

Teaching points:

- Smart test selection must be conservative and explainable.
- A selected test plan needs confidence, changed paths, selected jobs, skipped
  jobs, fallback reasons, and receipt freshness.
- Release gates require green upstream proof, canary or staging evidence,
  preflight, handoff artifacts, rollback, and cost stop conditions.
- CI is not green because it passed; it is green when the right proof ran.

Exercise:

- Map changed-path families to proof lanes and release blockers.

Output:

- `templates/proof_lane_map.md` filled for the participant repo.

### 4:30-5:15 - OCAL Long-Running Agent Governance

Required teaching points:

| Topic | Teaching Point |
| --- | --- |
| Host owns loop | The model never controls daemon lifecycle. |
| Preview before arming | No execution without a separate human arming action. |
| SQLite truth | Runtime state is durable; filesystem mirrors are generated. |
| Budgets and circuit breakers | No unbounded swarms or infinite spend. |
| Permissions | Shell, edit, git, MCP, and worker permissions are scoped by the host. |
| Guardrails and constraints | Runtime-enforced, not prompt memory. |
| Fan-out | Map-reduce uses max parallelism and isolation. |
| Incubator | Hard tasks mature through scout, idea, critic, prototype, and review passes. |
| Assertions | Structured output contracts make agent output checkable. |
| CLI/API | Status, task listing, pause, resume, abort, and event streams make runs observable. |
| Safety invariant | Participant examples stay preview-only unless an instructor explicitly arms a sandbox run. |

Inert sketch for discussion only:

```yaml
# INTENTIONALLY NOT EXECUTABLE: missing OCAL sentinels and missing arming action.
version: v1
intent: daemon
confirm: PREVIEW_ONLY_PLACEHOLDER
job:
  name: Training preview
  objective: Show what bounded long-running work would need before execution.
loop:
  policy: bounded
  circuit_breaker:
    max_consecutive_errors: 2
    on_trip: pause
permissions:
  shell: ask
  edit: deny
  git_push: deny
```

Output:

- `templates/ocal_preview_runbook.md` completed.

### 5:15-5:45 - Practicum

Teams assemble a Day 1 proof capsule:

- Repo baseline
- Risk register
- Token budget
- Tool permissions
- Model routing
- Security policy
- Proof lane map
- OCAL preview runbook
- Merge witness for one candidate change

## Day 2 Morning Theme

**VEOX miracle-work teardown.**

The morning studies the operating pattern behind "impossible" agent-first work:
research-to-code briefs, decomposition, bounded exploration, map-reduce
execution, proof lanes, and leadership review. Treat "miracle work" as a
teachable pattern, not an unsupported claim.

## Day 2 Morning Schedule

| Time | Module | Output |
| --- | --- | --- |
| 8:30-9:00 | Day 1 recap and readiness gate | Control-plane checklist |
| 9:00-10:00 | How VEOX sets up impossible projects | Research-to-code brief |
| 10:00-10:45 | Miracle-work teardown | Execution pattern library |
| 11:00-11:45 | Multi-agent map-reduce engineering | Task cell graph |
| 11:45-12:30 | Long-running work that runs forever responsibly | OCAL/Jankurai/JeRyu operating model |
| 12:30-1:00 | Certification challenge | Evidence review |

## Day 2 Morning Modules

### 8:30-9:00 - Readiness Gate

Teams review whether their Day 1 controls are sufficient to permit agent work:

- Is there a training branch or sandbox?
- Are secrets and regulated data excluded?
- Are write scopes bounded?
- Are proof commands known?
- Are stop conditions defined?
- Is there a human owner for promotion?

### 9:00-10:00 - How VEOX Sets Up Impossible Projects

Teaching points:

- Start with a research-to-code brief, not a task list.
- Identify invariants, protocols, APIs, and acceptance evidence before agents
  implement.
- Split unknowns into scout work, not implementation work.
- Keep business goals, technical constraints, and proof lanes in the same
  dossier.

Output:

- Research-to-code brief.

### 10:00-10:45 - Miracle-Work Teardown

Pattern library:

- Control plane first
- Small disjoint cells
- Parallel exploration before implementation
- Contract and invariant extraction
- Proof lane before patch
- Reducer owns integration
- Leadership review asks for evidence, not status theater

Output:

- Execution pattern library.

### 11:00-11:45 - Multi-Agent Map-Reduce Engineering

Teaching points:

- Map tasks must have disjoint write scopes.
- Workers need ownership, forbidden paths, dependencies, stop conditions, and
  proof commands.
- Reducers integrate findings or patches and reject work without receipts.
- Parallelism is capped by review capacity and merge conflict risk.

Output:

- Task cell graph with owners and proof lanes.

### 11:45-12:30 - Long-Running Work That Runs Forever Responsibly

Teaching points:

- OCAL provides bounded daemon governance.
- Jankurai supplies repo conformance and proof discipline.
- JeRyu supplies Git/test/release evidence and risk gates.
- The operating model is: preview, bound, execute in isolation, prove, witness,
  promote, release or rollback.

Output:

- OCAL/Jankurai/JeRyu operating model diagram in prose.

### 12:30-1:00 - Certification Challenge

Teams present a five-minute evidence review:

- The work is bounded.
- The agent has least privilege.
- The repo has proof lanes.
- The data is safe.
- The release or rollback path is known.
- The next human decision is explicit.

## Day 2 Afternoon Theme

**Teams convert their impossible project into executable work.**

## Day 2 Afternoon Schedule

| Time | Sprint | Output |
| --- | --- | --- |
| 1:00-1:30 | Project intake and triage | Project dossier |
| 1:30-2:15 | System and risk map | Architecture/risk map |
| 2:15-3:15 | Map-reduce decomposition | Disjoint work packets |
| 3:15-4:00 | Repo retrofit plan | Agent-first migration plan |
| 4:00-5:00 | First agent-ready task packets | Work packets and proof lanes |
| 5:00-5:45 | Leadership review | 30-day execution plan |

## Day 2 Afternoon Outputs

By the end of Day 2, each team should have:

- `templates/impossible_project_dossier.md` completed
- At least three disjoint work packets
- Proof lane map for each packet
- One reducer/integration packet
- Security and data safety notes
- Stop conditions
- 30-day execution plan

## Instructor Materials

Use:

- `instructor_runbook.md`
- `participant_workbook.md`
- `labs/lab_01_repo_audit.md`
- `labs/lab_02_context_token_budget.md`
- `labs/lab_03_tool_permissions.md`
- `labs/lab_04_ocal_daemon_design.md`
- `labs/lab_05_impossible_project_map_reduce.md`

## Validation

Participants should be able to explain:

- What changed from normal AI coding to agent-first delivery
- Which proof lane applies to a changed path
- Which actions the agent may and may not take
- Where generated code is allowed to change
- How a merge witness supports review
- How memory and skills are governed
- Why long-running agents require host-owned lifecycle and circuit breakers
- How an impossible project becomes disjoint packets and reducer work

