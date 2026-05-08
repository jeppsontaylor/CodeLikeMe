# What Executives Need To Know About Agent-First Software Speed

## AI Speed Reality

Code generation is becoming cheap. Verification is the bottleneck.

The teams that win will not be the teams that paste the most prompts. They will
be the teams that can turn agent work into reviewable, secure, tested,
observable, and releasable software with durable evidence.

## New Executive Question

The central question is:

> Can this team prove agent work safely?

Useful follow-ups:

- Which changed paths require which proof lanes?
- Who owns the generated code, contracts, data model, and release path?
- What evidence would convince us this change is safe?
- What can the agent do without approval?
- What is the rollback plan?
- What review debt is accumulating as code volume increases?

## Agent-First Company

An agent-first company treats the engineering system as an operating system for
human-agent teams:

- Repos are structured for ownership and locality.
- CI routes proof by changed path.
- Security controls are least-privilege and audited.
- Release gates produce canary, handoff, rollback, and cost evidence.
- Memory and skills are governed context, not uncontrolled folklore.
- Learning loops convert successful work into reusable standards.

## Tool Roles

| Tool/System | Role |
| --- | --- |
| Codex | Coding work, multi-agent workflows, worktrees, skills, background tasks, and PR-oriented execution. |
| OpenCode | Open terminal agent workflows with Plan/Build modes, permissions, subagents, MCP, and skills. |
| Hermes | Persistent memory, skills, messaging, MCP, session search, and defense-in-depth agent operations. |
| OCAL | Host-owned daemon control for long-running work: preview, budgets, circuit breakers, permissions, state, and event streams. |
| Jankurai | Repo proof standard: no proof, no merge; owner maps, test maps, generated zones, proof lanes, audit, merge witness. |
| JeRyu | Git/test/release control plane: smart test selection, proof receipts, risk gates, evidence capsules, release safety. |

## Risk Register

| Risk | Executive Control |
| --- | --- |
| Prompt injection | Source hierarchy, context scanning, trusted/untrusted separation, tool-call validation. |
| Secret leaks | No production secrets in prompts or labs, secret scanning, MCP credential filtering, artifact review. |
| Broad permissions | Least privilege by lane, explicit approvals, denied destructive commands, scoped write paths. |
| False-green CI | Changed-path proof routing, required proof receipts, merge witness review. |
| Release chaos | Canary evidence, preflight, handoff artifacts, rollback, version and changelog discipline. |
| Review debt | Review capacity metrics, reducer roles, proof-first PRs, smaller packets. |
| Generated drift | Generated-zone manifests, source-first edits, regeneration commands, contract proof. |
| Tool supply chain | Pinned tools, reviewed skills/MCP configs, provenance and dependency scanning. |
| Cost runaway | Token budgets, model routing, spend alerts, tool-call caps, stop conditions. |

## Metrics

Track:

- Lead time
- Proof coverage
- Token/model spend
- Review load
- Rollback readiness
- Security findings
- Eval pass rate
- False-green incidents
- Merge witness completeness
- Percentage of agent PRs with mapped owner/test lanes

## Governance

Minimum governance model:

- Approval gates for write, shell, network, git, MCP, secrets, and release
  actions.
- Least-privilege agent permission profiles.
- Audit receipts for material work.
- Data policy for prompts, logs, screenshots, evals, and memory.
- Release gates that require evidence before promotion.
- Incident path for prompt injection, secret exposure, and false-green CI.

## Investment Thesis

Fund repo retrofits and proof infrastructure before expecting autonomous speed.

High-leverage investments:

- Agent-first repo standards
- One-command fast validation
- Test maps and proof lanes
- Security scanning and artifact review
- Generated contract pipelines
- Merge witness automation
- Release and rollback evidence
- Skills and memory governance
- Pilot impossible-project teams with reducer/integration ownership

## Board-Level Ask

Select three impossible projects and require evidence-carrying execution plans.

Each plan should include:

- Business outcome
- Repo and system scope
- Data sensitivity
- Disjoint work packets
- Proof lanes
- Security controls
- Review capacity
- Release/rollback path
- Budget caps
- 30/60/90 milestones

