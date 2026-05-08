# Lab 01 - Repo Audit

## Goal

Identify whether a repo is ready for agent-first delivery and produce a repair
queue for the highest-risk gaps.

## Inputs

- One repo or sandbox
- Current test commands
- Current CI config
- Current release process
- Any existing agent instructions or coding standards

## Steps

1. Find read-first files:

   - `AGENTS.md`
   - `README.md`
   - `CONTRIBUTING.md`
   - `docs/testing.md`
   - CI workflow files
   - release docs
   - generated-code markers

2. Identify owner boundaries:

   - UI
   - API
   - domain/application logic
   - database
   - contracts/generated clients
   - workers/jobs
   - infrastructure/ops
   - AI/data exception zones

3. Find proof lanes:

   - fast
   - contract
   - database
   - web
   - e2e
   - security
   - observability
   - audit
   - release

4. Identify generated/read-only zones:

   - generated clients
   - lockfiles
   - schema outputs
   - build artifacts
   - migration outputs

5. Score risks:

   | Risk | Present? | Evidence | Repair |
   | --- | --- | --- | --- |
   | No root agent instructions | | | |
   | No one-command fast validation | | | |
   | Ownerless paths | | | |
   | Unmapped proof | | | |
   | Generated drift | | | |
   | Secret sprawl | | | |
   | Overbroad agent permissions | | | |
   | False-green CI | | | |
   | Release readiness gap | | | |

## Output

Create a repair queue:

```text
1. Gap:
   Owner:
   Files:
   Proof:
   Stop condition:
```

## Done When

- Top five repo-readiness gaps are known.
- Each gap has an owner and a proof command.
- No production secrets or private data were copied into the lab artifact.

