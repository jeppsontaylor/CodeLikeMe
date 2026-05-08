# OCAL Preview Runbook

This is a preview-only design artifact. It must not include a live arming line
or target a production repo.

## Job

Name:

Objective:

Non-goals:

Human owner:

Sandbox target:

## Stop Conditions

| Condition | Evidence | Action |
| --- | --- | --- |
| | | |

## Budgets

| Budget | Limit |
| --- | ---: |
| Wall time | |
| Iterations | |
| Consecutive errors | |
| Max parallel workers | |
| Token/model spend | |
| Changed files | |

## Permissions

| Permission | Setting | Reason |
| --- | --- | --- |
| shell | | |
| edit | | |
| git commit | | |
| git push | deny | |
| MCP | | |
| workers | | |

## Guardrails

| Guardrail | Scope | Action |
| --- | --- | --- |
| No force push | shell/git | block |
| No secrets | input/output/diff | block |
| No generated hand edits | file diff | block |
| Proof required | promotion | block promotion |

## Inert Sketch

```yaml
# INTENTIONALLY NOT EXECUTABLE.
# Missing OCAL sentinels and missing separate human arming action.
version: v1
intent: daemon
confirm: PREVIEW_ONLY_PLACEHOLDER
job:
  name:
  objective:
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

## Promotion Evidence

- Tests identified:
- Scope bounded:
- Plan reviewed:
- Prototype validated:
- Rollback known:
- Critical objections resolved:

