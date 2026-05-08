# Templates README

## Vision

Templates are the reusable operating forms that make agent-first work
repeatable after the training. They should be easy to fill in during a workshop
and strong enough to become the first version of a team's internal operating
standard.

The templates should preserve the curriculum's discipline: owners, proof,
permissions, generated-zone control, receipts, stop conditions, and executive
decision points.

## What These Templates Are

- Fillable Markdown artifacts.
- Starting points for team standards and handoffs.
- Designed for live use during the two-day sprint, Day 3 dojo, and executive
  briefing.
- Evidence-oriented rather than decorative.

## What These Templates Are Not

- Not final legal, security, or compliance policies.
- Not a substitute for local repo manifests or CI configuration.
- Not auto-generated truth.
- Not a place for secrets, production credentials, or survey identities.

## Template Inventory

| Template | Vision | What It Is | What It Is Not | Improvement Guidance |
| --- | --- | --- | --- | --- |
| `agent_risk_register.md` | Make agent risks visible and owned. | A table for prompt injection, secrets, overbroad agency, false-green CI, generated drift, review debt, release chaos, and cost runaway. | Not a full enterprise risk system. | Add risks only when they map to controls and proof. Avoid vague risk language. |
| `agent_first_repo_baseline.md` | Define first repo-retrofit moves. | Read-first files, owner map draft, test map draft, generated zones, hard blocks, and 30-day repairs. | Not a complete Jankurai manifest. | Keep path/control/proof fields precise. Add local examples only if reusable. |
| `proof_lane_map.md` | Route changed paths to proof. | Lane table plus changed-path routing and receipt requirements. | Not CI itself. | Add commands and artifacts for a specific repo when adapting, but keep the generic template clean. |
| `merge_witness.md` | Make merge readiness reviewable. | Scope, proof, risk review, decision, rollback, and receipt paths. | Not a rubber stamp for unproved changes. | Strengthen rejection criteria when teams struggle with review debt. |
| `ocal_preview_runbook.md` | Design long-running work safely before execution. | Preview-only job, stop conditions, budgets, permissions, guardrails, inert sketch, promotion evidence. | Not an executable OCAL script. | Keep inert sketch visibly non-executable and never add live arming. |
| `impossible_project_dossier.md` | Turn a large project into controlled work packets. | Objective, systems, invariants, data safety, map packets, reducer, stop conditions, 7-day and 30-day plans. | Not a project-management replacement. | Add clearer reducer and conflict-policy fields if implementation teams need them. |
| `executive_30_60_90.md` | Convert executive interest into funded operating change. | 30/60/90 objectives, metrics, and decisions. | Not a strategy deck. | Keep board-level ask concrete and measurable. |

## Editing Rules for Future Agents

- Keep templates generic unless the user asks for client-specific customization.
- Preserve blank fields for workshop use.
- Do not overfill templates with explanatory prose.
- If creating a client-specific variant, put client-specific copies in a new
  clearly named folder and avoid changing the neutral base templates.
- Keep legal and security policy language as prompts for review, not final
  authoritative policy.

## Validation Expectations

After editing templates, run from `expert_developer/`:

```sh
rtk rg -n "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" templates
rtk rg -n "OCAL_ARM[[:space:]]+RUN_FOREVER" templates
```

Expected: no output.

Also check:

- Each template has enough structure to be useful.
- No template requires production data.
- OCAL content remains preview-only.

