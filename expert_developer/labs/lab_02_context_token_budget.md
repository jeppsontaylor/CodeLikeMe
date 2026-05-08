# Lab 02 - Context and Token Budget

## Goal

Design a context plan that lets agents work quickly without pasting large,
private, stale, or irrelevant material into the prompt.

## Inputs

- One common engineering task
- Read-first file list from Lab 01
- Current agent instructions or coding rules
- Recent logs or CI output, if sanitized

## Steps

1. Define the task.

   ```text
   Task:
   Expected change:
   Risk level:
   Required proof:
   ```

2. Classify context.

   | Context | Include now | Retrieve later | Summarize | Exclude |
   | --- | --- | --- | --- | --- |
   | Root instructions | | | | |
   | Owner docs | | | | |
   | Test docs | | | | |
   | Relevant source files | | | | |
   | Generated files | | | | |
   | Logs | | | | |
   | Secrets/config | | | | |
   | Prior chat | | | | |

3. Define the read order.

   ```text
   1.
   2.
   3.
   ```

4. Define what belongs in memory or skills.

   | Candidate | Type | Keep? | Reason |
   | --- | --- | --- | --- |
   | Stable project convention | Procedural memory/skill | | |
   | User preference | User memory | | |
   | Temporary bug output | Session-only | | |
   | Secret-bearing config | Exclude | | |

5. Define compression rules.

   - Logs: keep command, exit code, first failing error, artifact path.
   - Diffs: summarize changed behavior and list files.
   - Search results: keep path and line reference, not whole files.
   - CI output: keep failed job, failing command, artifact, rerun link.

## Output

Token budget:

```text
Task:
Max initial files:
Max log lines:
Must-read files:
Retrieve-on-demand files:
Never include:
Memory/skill updates:
Receipt path:
```

## Done When

- The agent can start with a bounded context pack.
- Sensitive data is explicitly excluded.
- The team knows what evidence to save after the task.

