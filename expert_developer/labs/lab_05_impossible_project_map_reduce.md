# Lab 05 - Impossible Project Map-Reduce

## Goal

Convert a large, ambiguous project into bounded work packets that can be safely
assigned to agents and reduced into a coherent execution plan.

## Inputs

- Impossible project candidate
- Repo audit
- Risk register
- Proof lane map
- Tool permission matrix

## Steps

1. Write the objective.

   ```text
   Project:
   Business outcome:
   Technical outcome:
   Non-goals:
   Deadline or decision date:
   ```

2. Identify invariants.

   | Invariant | How to prove |
   | --- | --- |
   | | |
   | | |
   | | |

3. Split unknowns from implementation.

   | Unknown | Research packet | Stop condition |
   | --- | --- | --- |
   | | | |
   | | | |

4. Create disjoint map packets.

   Packet template:

   ```text
   Packet:
   Owner:
   Objective:
   Read-first files:
   Write scope:
   Forbidden paths:
   Dependencies:
   Proof command:
   Artifact:
   Stop conditions:
   Final receipt:
   ```

5. Add reducer packet.

   ```text
   Reducer owner:
   Inputs accepted:
   Inputs rejected:
   Conflict policy:
   Integration proof:
   Release blockers:
   Final handoff:
   ```

6. Check concurrency risks.

   | Risk | Mitigation |
   | --- | --- |
   | Shared file conflicts | |
   | Generated-zone edits | |
   | Shared schema changes | |
   | Test fixture conflicts | |
   | Review bottleneck | |
   | Release coupling | |

## Output

- Impossible-project dossier
- Three or more disjoint packets
- One reducer packet
- Proof lane for each packet
- 7-day and 30-day plan

## Done When

- Packets can be assigned independently.
- Write scopes do not overlap.
- Each packet has proof and stop conditions.
- The reducer has authority to reject unproved work.

