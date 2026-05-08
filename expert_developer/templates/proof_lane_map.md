# Proof Lane Map

Repo:

Owner:

Date:

| Lane | Purpose | Command | Artifact | Blocks Merge? |
| --- | --- | --- | --- | --- |
| fast | Deterministic local proof for most edits | | | |
| contract | API/schema/client generation and drift checks | | | |
| db | Migrations, constraints, data isolation | | | |
| web | Typecheck, component tests, rendered UX | | | |
| e2e | Critical journeys | | | |
| security | Secrets, dependencies, SBOM/SCA, workflow lint | | | |
| observability | Traces, request IDs, structured failures | | | |
| audit | Repo conformance and hard-rule findings | | | |
| release | Launch gates, rollback, integrity evidence | | | |

## Changed Path Routing

| Changed path | Required lanes | Fallback when unmapped |
| --- | --- | --- |
| | | full validation |

## Receipt Requirements

Each lane receipt must include:

- Command
- Exit code
- Artifact path
- Changed paths
- Owner
- Timestamp
- Known skipped proof
- Rerun command
- Failure interpretation

