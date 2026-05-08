# Source Notes

These notes ground the curriculum in local repository material and current
external documentation checked on 2026-05-08. Local source repositories and
documents were used as read-only source material.

## Local Sources

| Source | Curriculum Use |
| --- | --- |
| `/Users/bentaylor/Code/CodeLikeMe/OCAL.md` | Host-owned daemon lifecycle, preview-before-arming, SQLite state, circuit breakers, permissions, guardrails, fan-out, incubator, assertions, CLI/API observability, and safety invariants. |
| `/Users/bentaylor/Code/CodeLikeMe/Jankurai/agent/JANKURAI_STANDARD.md` | Prime directive, no-proof/no-merge doctrine, hard blocks, owner maps, test maps, generated zones, proof lanes, audit outputs, merge witness, and release evidence. |
| `/Users/bentaylor/Code/CodeLikeMe/Jankurai/docs/agent-native-standard.md` | Agent-first repo doctrine: machine-obvious ownership, proof routing, generated-zone control, small files, target stack, hard gates, and defect-class framing for vibe coding. |
| `/Users/bentaylor/Code/CodeLikeMe/Jankurai/docs/audit-rubric.md` | Failure taxonomy and scoring dimensions for ownership, contracts, proof lanes, security, code shape, data truth, observability, context economy, and build speed. |
| `/Users/bentaylor/Code/CodeLikeMe/Jankurai/docs/testing.md` | Proof lanes, receipts, rendered UX QA, security evidence, migration safety, proofbind, proofmark, merge witness, and evidence handoff expectations. |
| `/Users/bentaylor/Code/CodeLikeMe/JeRyu/docs/MISSION.md` | Agent-native Git/control-plane framing: evidence capsules, confidence gates, risk gates, proof receipts, scoped authority, install safety, and shared CLI/TUI/MCP semantics. |
| `/Users/bentaylor/Code/CodeLikeMe/JeRyu/docs/VTI.md` | Smart test selection: changed files to conservative validation plans, selected/full/docs-only modes, confidence, and stale proof receipt rejection. |
| `/Users/bentaylor/Code/CodeLikeMe/JeRyu/docs/release.md` | Release readiness: green upstream pipeline, canary evidence, preflight, handoff artifacts, rollback guidance, launch gates, and cost stop conditions. |
| `/Users/bentaylor/Code/CodeLikeMe/AIMakerspace9/00_Docs/Session_Sheets` | Agent loop, memory, deep agents, deep research, synthetic data, evals, MCP connectors, LLM servers, guardrails, and caching. |
| `/Users/bentaylor/Code/CodeLikeMe/tips` | Prior curriculum drafts and positioning, consolidated into a cleaner worker-ready package. |

## External Sources Checked

| Source | Current Notes Used |
| --- | --- |
| OpenCode Agents docs: `https://opencode.ai/docs/agents/` | OpenCode currently describes Build and Plan as built-in primary agents, General and Explore as built-in subagents, restricted planning through permissions, subagent invocation, per-agent configuration, wildcard permissions, and explicit permission keys for read, edit, bash, MCP-like tool surfaces, web, LSP, skills, and task delegation. |
| OpenCode Skills docs: `https://opencode.ai/docs/skills` | Skills are reusable instruction packages that can be governed through agent permissions and project-level configuration. Treat skills as procedural memory that needs review, ownership, and permission boundaries. |
| Hermes Persistent Memory docs: `https://hermes-agent.nousresearch.com/docs/user-guide/features/memory/` | Hermes uses bounded curated memory, separate memory/user stores, duplicate prevention, security scanning, SQLite-backed session search, and optional external memory providers. |
| Hermes Security docs: `https://hermes-agent.nousresearch.com/docs/user-guide/security` | Hermes documents defense-in-depth boundaries including user authorization, command approval, container isolation, MCP credential filtering, context file scanning, cross-session isolation, input sanitization, and platform authorization. |
| Hermes MCP docs: `https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp` | Hermes can connect to external MCP tool servers, supports stdio and HTTP servers, automatic tool discovery, resources/prompts, and per-server filtering. The curriculum treats MCP as a power interface that must be filtered, not as a trust boundary. |
| Hermes Agent docs: `https://hermes-agent.nousresearch.com/docs/` | Current overview emphasizes agent-curated memory, periodic nudges, autonomous skill creation, FTS5 cross-session recall, multiple terminal backends, scheduled automations, messaging gateways, isolated subagents, MCP support, and command/security controls. |
| OpenAI Codex page: `https://openai.com/codex/` | Codex is positioned as a coding agent for real engineering work, multi-agent workflows, worktrees, cloud environments, skills, PR-ready work, quality/review support, and always-on background work. |
| OpenAI Codex app announcement: `https://openai.com/index/introducing-the-codex-app/` | Codex app adds a desktop command center framing for skills, automations, sandboxed/local controls, review queues, multi-agent refinement, team-shared skills, and cross-surface use in app, CLI, web, and IDE extension. |
| OpenAI gpt-oss announcement: `https://openai.com/index/introducing-gpt-oss/` | gpt-oss-120b and gpt-oss-20b are open-weight reasoning models with Apache 2.0 licensing, tool-use support, 128k context, local/on-device deployment options, reasoning-effort controls, and safety evaluation framing. |

## Curriculum Decisions From Sources

| Decision | Source Basis |
| --- | --- |
| Title the engineering sprint "From Vibe Coding to Evidence-Carrying Velocity" | Jankurai frames vibe coding as a defect class and uses no-proof/no-merge doctrine. |
| Make proof lanes, owner maps, generated zones, and merge witnesses core Day 1 outputs | Jankurai standard, audit rubric, and testing docs require mapped validation and durable evidence. |
| Treat "verification is the bottleneck" as the executive thesis | Jankurai/JeRyu both focus on proof, receipts, risk gates, and release evidence rather than code generation alone. |
| Add smart test selection and proof receipts | JeRyu VTI uses conservative changed-path routing and receipt freshness. |
| Add release and rollback planning | JeRyu release notes define green pipelines, preflight, canary/handoff evidence, and rollback stop conditions. |
| Include OCAL but keep examples preview-only | OCAL requires host-owned lifecycle and separate human arming; participant examples must not start live long-running work. |
| Teach OpenCode Plan/Build and permissions | OpenCode docs distinguish restricted Plan from tool-enabled Build and support per-tool/per-agent permissions. |
| Teach skills and memory as governed context surfaces | OpenCode skills, Codex skills, and Hermes memory docs show reusable procedural knowledge and bounded persistent memory, both needing ownership, permission, and capacity discipline. |
| Include MCP security | AIMakerspace MCP material and Hermes security docs both surface prompt injection, credential leakage, and tool filtering risks. |
| Add hosted/open-weight model routing | AIMakerspace LLM server material and OpenAI gpt-oss docs support a model-routing policy across hosted, managed, and open-weight deployments. |
| Add executive 30/60/90 rollout | Survey shows strong CTO/VP attendance and high criticality scores. |
| Brand the package as VEOX while keeping source claims grounded | The DOCX/PDF package uses VEOX visual identity, while technical claims remain tied to local standards and official docs. |

## Source Cautions

- Jankurai, JeRyu, and OCAL are local reference systems and standards for this
  package. The curriculum should present them as reference controls and lab
  systems unless a client has explicitly adopted them.
- External agent tools change quickly. Instructor prep should re-check current
  OpenCode, Hermes, and OpenAI documentation before delivery.
- No claim in this curriculum depends on private participant identities.
