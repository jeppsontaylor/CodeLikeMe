# Instructor Runbook

## Purpose

This runbook helps instructors deliver the agent-first engineering sprint with
high technical standards, strong privacy posture, and reproducible participant
artifacts.

## Instructor Operating Rules

- Keep participant work in training branches or disposable sandboxes.
- Do not use production secrets, customer data, or private survey identities.
- Do not arm long-running OCAL-style runs in participant repos during core
  training.
- Prefer preview-only examples, dry runs, and explicit human approval gates.
- Require receipts for material work: command, exit code, artifact, owner,
  failure interpretation, and rerun path.
- Treat tool demos as interchangeable; the standard is proof-carrying delivery.

## Room Setup

Before participants arrive:

- Confirm projector and network.
- Prepare a demo repo with intentional agent failure modes.
- Prepare a clean reference repo or reference folder with agent instructions,
  owner map, test map, generated zones, proof lanes, security policy, and merge
  witness.
- Confirm local tools for PDF/workbook display.
- Print or distribute participant workbook and templates.
- Prepare a private channel for receipts and questions.

## Delivery Rhythm

Each module follows this pattern:

1. Frame the risk.
2. Show the control.
3. Show a small example.
4. Have teams apply it to their repo.
5. Collect a receipt.

Avoid long tool monologues. Senior teams learn faster when every concept lands
as a concrete repo control.

## Day 1 Checkpoints

| Time | Instructor Check |
| --- | --- |
| 9:00 | Every team has a repo or sandbox target. |
| 10:15 | Every team has at least three risks in the risk register. |
| 11:30 | Every team has owner/test/generated-zone gaps identified. |
| 12:15 | Every team has a context budget for one task. |
| 2:00 | Every team has tool permissions drafted. |
| 3:30 | Every team has security and MCP rules. |
| 4:30 | Every team has proof lanes mapped. |
| 5:45 | Every team has a Day 1 proof capsule. |

## Day 2 Checkpoints

| Time | Instructor Check |
| --- | --- |
| 9:00 | Readiness gate complete. |
| 10:00 | Research-to-code brief complete. |
| 11:45 | Task cell graph has disjoint write scopes. |
| 1:30 | Impossible-project dossier started. |
| 3:15 | Work packets include proof lanes and stop conditions. |
| 5:00 | Leadership review asks for evidence, not confidence claims. |
| 5:45 | 30-day execution plan complete. |

## Safety Escalations

Stop the exercise if:

- A participant attempts to use production secrets.
- A live repo target has no branch, sandbox, or rollback plan.
- An agent is granted broad shell/edit/network access without a lane reason.
- A work packet requires generated-zone hand edits.
- Teams cannot identify proof evidence for a risky change.
- Any participant doc or shared receipt exposes email addresses, names, tokens,
  private keys, or raw customer data.

## OCAL Guidance

Teach OCAL as a host-governed control surface:

- Preview first.
- Host owns lifecycle.
- SQLite is runtime truth.
- Mirror files are generated.
- Permissions and guardrails are runtime controls.
- Budgets and circuit breakers are mandatory.
- Fan-out needs max parallelism and isolation.
- Incubators mature hard tasks through evidence before promotion.

Core training uses inert sketches only. Full live daemon arming is outside the
core participant flow and requires instructor, repo owner, and sandbox approval.

## Receipts

For each team, collect:

- Repo baseline receipt
- Risk register receipt
- Token budget receipt
- Permission matrix receipt
- Proof lane map receipt
- Merge witness receipt
- Impossible-project dossier receipt
- 30-day plan receipt

Receipt format:

```text
Team:
Artifact:
Owner:
Files or repo scope:
Commands run:
Exit codes:
Artifacts produced:
Known gaps:
Next rerun:
Decision needed:
```

## Final Handoff Requirements

Each team must present:

- One concrete risk they can now control.
- One proof lane they will add or improve.
- One agent permission they will restrict.
- One impossible-project packet ready for execution.
- One executive decision needed in the next 30 days.

