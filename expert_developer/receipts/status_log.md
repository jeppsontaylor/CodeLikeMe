# Status Log

Date: 2026-05-08
Last updated: 2026-05-08 after LaTeX/PDF refresh

## Current Pass

- Refreshed the maintained LaTeX/PDF sources so print artifacts match the
  ZYAL-first Markdown package.
- Updated `syllabus_2_day.tex` with the new title, Day 1 firehose structure,
  Day 2 impossible-project flow, certification hard gates, AIMakerspace9
  placement signal, and refreshed lab/template inventory.
- Updated `executive_sprint_3hr.tex` around executive decisions: proof
  capacity, review debt, model/tool budget, MCP risk, data boundaries,
  governance cadence, and 30/60/90 actions.
- Updated `statement_of_work_agent_first_training.tex` to match the current
  SOW scope, ZYAL preview runbook language, lead instructors, fixed US $30,000
  fee, two-payment structure, counsel-review warning, exclusions,
  confidentiality, IP, limitation, acceptance, and signatures.
- Validation completed: LaTeX builds passed; PDFs are 8 pages, 4 pages, and
  2 pages respectively; stale OCAL-era phrase scan passed; live agent-arm
  sentinel scan passed; `build/` contains PDFs only.

## Completed

- Created `expert_developer/` curriculum package tree.
- Copied source survey CSV exactly to `survey/master_code.csv`.
- Created aggregate-only survey analysis with 257 responses and no row-level
  identities.
- Created source notes tying curriculum decisions to ZYAL, OCAL legacy
  context, AIMakerspace9, tips, and refreshed official-tool rechecks needed
  before delivery.
- Created two-day engineering sprint syllabus in Markdown.
- Created three-hour executive sprint in Markdown.
- Created executive briefing.
- Created optional Day 3 implementation dojo.
- Created instructor runbook and participant workbook.
- Created multiple participant labs and reusable operating templates.
- Added future-agent README files for package, labs, templates, survey,
  receipts, tools, DOCX tooling, and VEOX brand assets.
- Added VEOX brand assets under `assets/brand/`:
  - `veox_logo_full.png`
  - `veox_logo_whitebg.png`
- Rewrote the SOW as a counsel-reviewable two-page training SOW:
  - Fixed fee: `US $30,000`
  - `US $15,000` due upon signature and before travel is booked or commenced
  - `US $15,000` due upon completion of training delivery
  - Includes two-day engineering sprint, materials, planning call, executive
    briefing, and post-delivery handoff
  - Excludes optional Day 3 unless added by written change order
  - Includes travel/expenses, IP/license, confidentiality, no guaranteed
    outcome, limitation of liability, independent contractor, governing law
    placeholder, acceptance, and signatures
- Upgraded DOCX tooling under `tools/docx/`:
  - `docx_manifest.json` for titles, audiences, and document profiles
  - VEOX-branded direct-OOXML generation with embedded logo media
  - Running headers/footers, page numbers, profile-specific styles, fixed table
    geometry, real lists, and repeated table headers
  - `audit_docx.py` for embedded-logo, PII, and agent-arm checks
  - `build_docx.py --source-only` for source inventory checks
- DOCX and QA regeneration succeeded after the source refresh.
- PDF regeneration succeeded after the source refresh.

## Safety Notes

- OCAL examples in participant materials are inert or preview-only.
- No armed long-running daemon block was added.
- Survey public materials contain aggregate counts only.
- Source repos and source documents were read only.
- `build/` has refreshed PDF artifacts only.
- `docx/` and `docx_qa/` were regenerated successfully.

## Open Follow-Ups

- Replace SOW placeholders before sending:
  - `[Effective Date]`
  - `[Client Legal Name]`
  - `[Provider Legal Name]`
  - `[State/Country]`
  - participant cap if different from `[25]`
- Have counsel review the SOW before signature.
- Re-check current vendor docs before live delivery because agent tools change
  quickly.
- Regenerate DOCX files after future Markdown changes with
  `tools/docx/build_docx.py --all --clean --brand veox`, then verify with
  `tools/docx/render_docx_qa.py --all --clean` and
  `tools/docx/audit_docx.py --all --require-logo --no-pii --no-agent-arm`.
