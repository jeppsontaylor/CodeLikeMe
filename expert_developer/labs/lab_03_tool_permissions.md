# Lab 03 - Tool Permissions

## Goal

Create least-privilege agent permission profiles for planning, building,
reviewing, release preparation, and long-running work.

## Inputs

- Tool list: Codex, OpenCode, Hermes, Claude/Cursor, MCP servers, CI, Git
- Repo risk register
- Proof lane map
- Security/data policy

## Permission Surfaces

| Surface | Examples |
| --- | --- |
| File read | source, docs, logs, generated artifacts |
| File edit | source, tests, docs, generated zones |
| Shell | build, test, install, network, destructive commands |
| Git | status, diff, branch, commit, push, tags |
| MCP | GitHub, database, browser, docs, internal APIs |
| Network | package installs, external docs, telemetry |
| Secrets | env vars, vault, tokens, CI credentials |
| Workers | subagents, background jobs, worktrees |

## Steps

1. Define profiles.

   | Profile | Purpose |
   | --- | --- |
   | Plan | Analysis and planning, no edits by default. |
   | Build | Scoped implementation with proof commands. |
   | Review | Diff analysis, no edits unless explicitly approved. |
   | Security | Scans and threat modeling, no broad write access. |
   | Release | Release evidence and handoff, human approval for promotion. |
   | Daemon preview | Design long-running work without execution. |

2. Fill the permission matrix.

   | Profile | Read | Edit | Shell | Git commit | Git push | MCP | Workers | Approval |
   | --- | --- | --- | --- | --- | --- | --- | --- | --- |
   | Plan | allow | ask/deny | ask | deny | deny | ask | ask | human |
   | Build | allow | scoped | allow listed | ask | deny | ask | scoped | lane owner |
   | Review | allow | deny | allow read-only | deny | deny | deny | deny | reviewer |
   | Security | allow | scoped docs/tests | allow scans | deny | deny | ask | deny | security owner |
   | Release | allow | scoped release docs | allow preflight | ask | ask/deny | ask | deny | release owner |
   | Daemon preview | allow | deny | deny/ask | deny | deny | deny | deny | instructor |

3. Define deny rules.

   Always deny unless a human explicitly approves in a sandbox:

   - Force push
   - Tag mutation
   - Production deploy
   - Secret printing
   - Database destructive commands
   - Broad recursive chmod/chown/delete
   - Editing generated outputs by hand
   - Unreviewed MCP server installation

4. Map profiles to proof lanes.

   | Lane | Allowed profile | Required human |
   | --- | --- | --- |
   | fast | Build | Engineer |
   | contract | Build | Contract owner |
   | db | Build + Security | DB owner |
   | security | Security | Security owner |
   | release | Release | Release owner |

## Output

Team permission policy with:

- Profiles
- Allow/ask/deny matrix
- Denied commands
- MCP server policy
- Human approval points
- Receipt path

## Done When

- No agent has broader authority than its lane requires.
- Dangerous commands have explicit approval requirements.
- MCP and secrets have a clear policy.

