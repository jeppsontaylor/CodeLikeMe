# Optional Day 3: Impossible Project Execution Dojo

## Objective

Turn one participant impossible project into concrete agent-ready execution:
bounded research, scoped implementation cells, proof lanes, reducer work,
release planning, and a 7-day/30-day handoff.

## Entry Conditions

Proceed only if:

- The target is a sandbox, training branch, or explicitly approved repo.
- Secrets and customer data are excluded.
- Write scopes are bounded.
- Proof commands are known or the first task is to discover them.
- A human owner can make promotion decisions.
- A stop condition is defined for cost, time, security, and uncertainty.

Stop if:

- The work needs production credentials.
- The project lacks a safe branch or sandbox.
- The team cannot identify proof evidence.
- Work packets overlap in write scope.
- The project owner cannot review outputs.

## Schedule

| Time | Module | Output |
| --- | --- | --- |
| 8:30-9:00 | Project readiness gate | Go/no-go |
| 9:00-10:30 | Parallel research and exploration agents | Findings packets |
| 10:45-12:00 | First scoped implementation cells | Draft PRs or patches |
| 1:00-2:30 | Verification, proof lanes, OCAL guarded daemons | Evidence receipts |
| 2:45-4:00 | Reduce phase | Integrated plan or patch |
| 4:00-5:00 | Release and rollback planning | Ship/rollback dossier |
| 5:00-5:45 | Final handoff | 7-day and 30-day execution plan |

## Module 1 - Project Readiness Gate

Checklist:

- Business objective is one sentence.
- Non-goals are explicit.
- Repo, service, and data boundaries are known.
- Owner and reviewer are named.
- Proof lanes exist or discovery is the first packet.
- Security risks are classified.
- Rollback or "do not ship" condition exists.

Output:

- Go/no-go decision.

## Module 2 - Parallel Research and Exploration Agents

Packet shape:

- Objective
- Read-first files
- Forbidden paths
- Questions to answer
- Proof commands to discover
- Output format
- Stop conditions

Example packets:

- Architecture scout
- Test/proof scout
- Security scout
- Data/contract scout
- Migration/release scout

Output:

- Findings packets with file references, risks, and recommended work cells.

## Module 3 - First Scoped Implementation Cells

Rules:

- One worker owns one write scope.
- No generated-zone edits by hand.
- No broad formatting.
- No shared files unless a reducer owns them.
- Each packet has a proof command and failure interpretation.

Output:

- Draft PRs, patches, or implementation plans with receipts.

## Module 4 - Verification and Guarded Daemons

Use normal proof lanes first. Use OCAL-style long-running design only as a
preview unless the instructor and repo owner explicitly approve a sandbox run.

Evidence checklist:

- Command run
- Exit code
- Artifacts produced
- Changed paths
- Known skipped proof
- Security findings
- Review questions
- Next rerun command

Output:

- Evidence receipts.

## Module 5 - Reduce Phase

Reducer responsibilities:

- Reject packets without receipts.
- Resolve conflicts by ownership and proof, not by preference.
- Preserve narrower correct work over broader plausible work.
- Convert findings into integration sequence.
- Identify release blockers.

Output:

- Integrated plan or patch.

## Module 6 - Release and Rollback Planning

Checklist:

- Version/changelog effect
- Migration or data impact
- Security gate
- Backup or recovery gate
- Monitoring gate
- Canary or staged rollout
- Rollback trigger
- Human approval point

Output:

- Ship/rollback dossier.

## Module 7 - Final Handoff

Required handoff:

- 7-day execution plan
- 30-day execution plan
- Owners
- Work packets
- Proof lanes
- Receipts
- Open risks
- Stop conditions
- Leadership decision needed

