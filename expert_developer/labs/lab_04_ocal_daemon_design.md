# Lab 04 - OCAL Daemon Design

## Goal

Design a preview-only long-running agent runbook that shows how bounded daemon
work would be controlled. This lab does not arm or execute a daemon.

## Safety Rule

Core training uses inert sketches only. Do not add a live arming line. Do not
target a real production repo. Do not grant broad shell, edit, git, MCP, or
worker permissions.

## Inputs

- One long-running task candidate
- Proof lane map
- Security policy
- Stop conditions
- Sandbox target, if one exists

## Steps

1. Define the job.

   ```text
   Name:
   Objective:
   Non-goals:
   Target repo/sandbox:
   Human owner:
   Risk:
   ```

2. Define stop conditions.

   | Condition | Evidence | Stop/continue |
   | --- | --- | --- |
   | Tests pass | | |
   | No generated-zone mutation | | |
   | Security scan green | | |
   | Budget reached | | |
   | No progress | | |
   | Human review required | | |

3. Define budgets and circuit breakers.

   | Budget | Limit |
   | --- | ---: |
   | Wall time | |
   | Iterations | |
   | Consecutive errors | |
   | Max workers | |
   | Max changed files | |
   | Token/model spend | |

4. Define permissions.

   | Permission | Setting | Reason |
   | --- | --- | --- |
   | shell | | |
   | edit | | |
   | git commit | | |
   | git push | deny | |
   | MCP | | |
   | workers | | |

5. Define fan-out and incubator policy.

   - Max parallel workers:
   - Isolation:
   - Scout pass:
   - Idea pass:
   - Critic pass:
   - Prototype pass:
   - Review pass:
   - Promotion evidence:

6. Draft an inert runbook sketch.

   ```yaml
   # INTENTIONALLY NOT EXECUTABLE.
   # Missing OCAL sentinels and missing separate human arming action.
   version: v1
   intent: daemon
   confirm: PREVIEW_ONLY_PLACEHOLDER
   job:
     name:
     objective:
     risk:
       - 
   loop:
     policy: bounded
     circuit_breaker:
       max_consecutive_errors:
       on_trip: pause
   permissions:
     shell:
     edit:
     git_push: deny
   ```

## Output

`templates/ocal_preview_runbook.md` completed.

## Done When

- The runbook is preview-only.
- The host owns lifecycle decisions.
- Stop conditions and budgets are explicit.
- No real repo can be affected by the sketch.

