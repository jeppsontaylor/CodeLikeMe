# Receipts README

## Vision

Receipts make the package maintainable by future agents. They record what was
changed, what was built, which validations ran, what passed, and what still
needs human attention. A future agent should never have to rely on chat history
alone to understand the state of this package.

## What This Folder Is

- Durable package-maintenance evidence.
- Build and validation history.
- Handoff notes for future improvement work.
- A place to record known risks and follow-ups.

## What This Folder Is Not

- Not raw command transcript storage.
- Not a place for survey identities, secrets, or private customer data.
- Not a replacement for rebuilding and revalidating after edits.
- Not source material for the training itself unless explicitly referenced.

## Receipt Inventory

| File | Vision | What It Is | What It Is Not | Improvement Guidance |
| --- | --- | --- | --- | --- |
| `status_log.md` | Human-readable package status. | Summary of completed work, safety notes, and open follow-ups. | Not a full changelog or legal record. | Update after material edits with changed artifacts, safety notes, and unresolved tasks. |
| `build_receipt.md` | Reproducible build/proof record. | Commands, validation checks, generated artifacts, page counts, and notes. | Not proof for future edits unless rerun. | Append or update whenever PDFs, survey analysis, privacy scans, or OCAL checks change. |

## Editing Rules for Future Agents

- Update receipts after material package changes.
- Include exact commands where useful.
- Record failures and corrections, not only clean final state.
- Keep receipts concise enough to read quickly.
- Do not paste long logs; summarize command, exit code, artifact, and failure
  interpretation.

## Minimum Receipt Fields

Use this shape for future package work:

```text
Date:
Changed files:
Commands run:
Exit codes:
Artifacts produced:
Validation results:
Known gaps:
Next recommended action:
```

## Validation Expectations

Receipts should mention, when relevant:

- Survey row count check.
- Email-pattern scan excluding `survey/master_code.csv`.
- OCAL live-arming sentinel scan.
- PDF builds and page counts.
- Build directory cleanliness.
- Counsel-review reminder for SOW changes.

