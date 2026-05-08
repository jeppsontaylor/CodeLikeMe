# Agent Risk Register

Project or repo:

Owner:

Date:

| Risk ID | Risk | Example Surface | Likelihood | Impact | Control | Proof | Owner | Status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R-001 | Prompt injection | Issues, docs, tool output, MCP resources | | | Source hierarchy, untrusted context isolation, tool-call validation | | | |
| R-002 | Secret leak | Prompts, logs, screenshots, env, MCP subprocesses | | | Secret scanning, redaction, no prod secrets in labs | | | |
| R-003 | Overbroad agency | Shell, edit, git, network, worker spawn | | | Least-privilege lane profiles | | | |
| R-004 | False-green CI | Tests pass without covering changed behavior | | | Changed-path proof lanes, receipts, witness | | | |
| R-005 | Generated drift | Generated clients or schemas hand-edited | | | Generated-zone manifest and regeneration commands | | | |
| R-006 | Review debt | Superhuman code volume exceeds review capacity | | | Smaller packets, reducer ownership, merge witness | | | |
| R-007 | Release chaos | No canary, rollback, handoff, or preflight evidence | | | Release gate and rollback dossier | | | |
| R-008 | Cost runaway | Unbounded agents or model calls | | | Budgets, quotas, stop conditions, alerts | | | |

Top stop conditions:

1.
2.
3.

