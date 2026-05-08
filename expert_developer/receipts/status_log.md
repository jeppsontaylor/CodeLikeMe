# Status Log

Date: 2026-05-08
Last updated: 2026-05-08 12:56 MDT

## Completed

- Created `expert_developer/` curriculum package tree.
- Copied source survey CSV exactly to `survey/master_code.csv`.
- Created aggregate-only survey analysis with 257 responses and no row-level
  identities.
- Created source notes tying curriculum decisions to OCAL, Jankurai, JeRyu,
  AIMakerspace9, tips, and refreshed official OpenCode, Hermes, and OpenAI
  docs checked on 2026-05-08.
- Created two-day engineering sprint syllabus in Markdown and LaTeX.
- Created three-hour executive sprint in Markdown and LaTeX.
- Created executive briefing.
- Created optional Day 3 implementation dojo.
- Created instructor runbook and participant workbook.
- Created five participant labs and seven reusable operating templates.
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
  - `audit_docx.py` for embedded-logo, PII, and OCAL-arm checks
  - Contact-sheet generation in `render_docx_qa.py`
- Generated VEOX-branded DOCX versions for all 31 Markdown documents under
  `docx/`.
- Rendered all DOCX outputs to QA PDFs and PNGs under `docx_qa/`, with four
  contact sheets.
- Built VEOX-branded PDFs under `build/`.
- Verified the SOW PDF and SOW DOCX render are both exactly two pages.

## Safety Notes

- OCAL examples in participant materials are inert or preview-only.
- No armed long-running daemon block was added.
- Survey public materials contain aggregate counts only.
- Source repos and source documents were read only.
- `build/` contains generated PDFs only.
- `docx/` contains generated DOCX files only.
- `docx_qa/` contains generated QA artifacts only.
- Every generated DOCX embeds `word/media/veox_logo_full.png`.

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
- Regenerate DOCX files after Markdown changes with
  `tools/docx/build_docx.py --all --clean --brand veox`, then verify with
  `tools/docx/render_docx_qa.py --all --clean` and
  `tools/docx/audit_docx.py --all --require-logo --no-pii --no-ocal-arm`.
