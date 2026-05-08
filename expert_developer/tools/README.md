# Tools README

## Vision

This folder contains reusable maintenance scripts for the curriculum package.
Tools should make the package easier to regenerate, verify, and hand off to
future agents without adding hidden dependencies or one-off manual steps.

## What This Folder Is

- A visible place for package-maintenance automation.
- Safe to edit when adding repeatable build or QA workflows.
- Intended for future agents maintaining the curriculum.

## What This Folder Is Not

- Not participant-facing training material.
- Not generated output.
- Not a place for credentials, survey row data, or private client material.

## Current Tools

| Folder | Purpose |
| --- | --- |
| `docx/` | Markdown-to-DOCX generation and render QA tooling. |

## Future-Agent Rules

- Prefer self-contained scripts or clearly documented dependencies.
- Keep generated artifacts out of `tools/`.
- Update `receipts/build_receipt.md` when scripts materially change.
- Do not add scripts that mutate files outside `expert_developer/` unless the
  user explicitly asks for it.

