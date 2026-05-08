# What Executives Need To Know About Agent-First Software Speed

## Objective

Give CTOs, CIOs, CDAOs, VPs of Engineering, product leaders, security leaders,
and founders a practical operating model for funding, governing, and measuring
agent-first software delivery.

## Executive Thesis

AI agents make code generation cheap. They do not make software automatically
safe, correct, reviewable, or releasable. The executive bottleneck moves from
"can the team write code?" to "can the team prove agent work safely?"

## Schedule

| Time | Module | Output |
| --- | --- | --- |
| 0:00-0:20 | The speed shift | Executive risk frame |
| 0:20-0:50 | Agent-first company OS | Operating model |
| 0:50-1:20 | Tool landscape: Codex, OpenCode, Hermes, OCAL, Jankurai, JeRyu | Tool strategy |
| 1:20-1:50 | Governance, security, CI, release | Control checklist |
| 1:50-2:20 | Portfolio of impossible projects | Prioritized bets |
| 2:20-2:50 | Metrics, budget, staffing, review debt | KPI dashboard |
| 2:50-3:00 | 30/60/90 plan | Executive action plan |

## Module 1 - The Speed Shift

Key message:

- The cost of generating code is falling.
- The cost of reviewing, proving, securing, and releasing code becomes the
  limiting factor.
- Agent-first strategy is not "buy licenses." It is a delivery-system upgrade.

Discussion:

- Where is the company already seeing AI acceleration?
- Where is review debt, CI fragility, or release risk increasing?
- Which teams can currently prove an agent-authored change?

Output:

- Executive risk frame.

## Module 2 - Agent-First Company OS

An agent-first company OS includes:

- Repo standards
- Agent instructions and skills
- Owner maps and test maps
- CI proof lanes
- Security and data policy
- Memory and context discipline
- Review and merge witnesses
- Release and rollback gates
- Metrics and governance cadence

Executive decision:

- Fund repo retrofits and proof infrastructure before expecting autonomous
  delivery at scale.

Output:

- Operating model.

## Module 3 - Tool Landscape

| Tool/System | Executive Role |
| --- | --- |
| Codex | Coding work, multi-agent workflows, worktrees, skills, and background engineering tasks. |
| OpenCode | Open terminal agent workflows, Plan/Build modes, subagents, permissions, MCP, and skills. |
| Hermes | Memory, skills, messaging, MCP, and persistent agent operations with security boundaries. |
| OCAL | Host-owned long-running daemon control with preview, budgets, circuit breakers, and observable lifecycle. |
| Jankurai | Agent-first repo proof standard: no proof, no merge; owner maps, proof lanes, generated zones, audit, witness. |
| JeRyu | Agent-native Git/test/release control plane: smart test selection, proof receipts, risk gates, release evidence. |

Output:

- Tool strategy by team maturity and risk level.

## Module 4 - Governance, Security, CI, Release

Executive control checklist:

- Least-privilege tool permissions
- No production secrets in prompts, transcripts, or training labs
- Prompt-injection defense for context files, issues, docs, and MCP outputs
- Security proof lane for risky changes
- CI proof routing by changed path
- Merge witness for agent-authored changes
- Release gates with rollback and evidence
- Budget caps for paid model/tool usage
- Audit receipts retained for review

Output:

- Control checklist.

## Module 5 - Portfolio of Impossible Projects

Examples:

- Migrate a legacy service to typed architecture
- Eliminate flaky CI across the top repositories
- Add end-to-end observability to critical flows
- Retrofit security proof lanes and secret scanning
- Replace hand-authored API clients with generated contracts
- Build an internal agent platform with governed MCP and skills

Prioritization criteria:

- Business value
- Proofability
- Data sensitivity
- Integration risk
- Review capacity
- Rollback readiness
- Learning value for future projects

Output:

- Three prioritized bets.

## Module 6 - Metrics, Budget, Staffing, Review Debt

KPI dashboard:

| Metric | Why It Matters |
| --- | --- |
| Lead time | Measures whether agent speed reaches delivery. |
| Proof coverage | Measures whether changes have routed evidence. |
| Review load | Shows whether code volume is outpacing human review. |
| False-green incidents | Finds CI that passed without proving the change. |
| Rollback readiness | Measures release safety. |
| Security findings | Tracks prompt injection, secret sprawl, supply-chain, and permission risk. |
| Token/model spend | Prevents unbounded automation cost. |
| Eval pass rate | Measures model/tool/prompt changes against expected behavior. |
| Merge witness completeness | Measures whether reviews have durable receipts. |

Staffing implications:

- Fund platform/proof infrastructure.
- Assign repo standard owners.
- Add security review capacity for agent tools.
- Create reducer/integration roles for multi-agent work.
- Measure review debt before expanding autonomous throughput.

Output:

- KPI dashboard draft.

## Module 7 - 30/60/90 Plan

30 days:

- Pick three pilot repos.
- Add agent instructions, owner maps, test maps, generated-zone policy, and
  proof lane inventory.
- Define tool permissions and data policy.
- Require merge witnesses on agent-heavy PRs.

60 days:

- Add CI-backed proof lanes for pilot repos.
- Add security, release, and rollback evidence.
- Launch first impossible-project packet with bounded agents.
- Review metrics weekly.

90 days:

- Ratchet proof requirements.
- Expand to more repos.
- Standardize skills and memory policies.
- Fund automation for recurring proof, review, and release evidence.
- Present board-level progress and risk posture.

Output:

- Executive action plan using `templates/executive_30_60_90.md`.

