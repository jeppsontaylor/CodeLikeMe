# DOCX Tools README

## Vision

The DOCX pipeline converts every Markdown curriculum document into a
VEOX-branded Word document with consistent professional formatting. It exists so
future agents can regenerate client-friendly `.docx` deliverables without
guessing, installing extra packages, or manually formatting documents one by
one.

## What This Tooling Is

- A manifest-driven Markdown-to-DOCX builder using direct OOXML.
- A repeatable VEOX-branded generator for all Markdown files under
  `expert_developer/`.
- A formatter for headings, paragraphs, bullets, numbered lists, code blocks,
  block quotes, and Markdown tables.
- A package-local logo embedder that writes VEOX media into generated DOCX
  files.
- A render QA helper that uses LibreOffice and `pdftoppm` to create page PNGs
  for visual review.
- A lightweight audit helper for embedded logos, public-doc PII, and OCAL arm
  sentinels.

## What This Tooling Is Not

- Not a full Markdown engine.
- Not a replacement for human review of legal language or curriculum quality.
- Not intended to ingest private source CSV data or produce a DOCX of
  `survey/master_code.csv`.
- Not a DOCX editor for arbitrary existing Word documents.

## Scripts

| Script | Purpose |
| --- | --- |
| `build_docx.py` | Converts Markdown files to VEOX-branded `.docx`, either one file or all package Markdown files. |
| `docx_manifest.json` | Maps source Markdown to title, subtitle, audience, and document profile. |
| `audit_docx.py` | Checks generated DOCX files for logo embedding, public PII, and live OCAL arm patterns. |
| `render_docx_qa.py` | Renders generated `.docx` files to PDFs, page PNGs, and contact sheets for QA. |

## Standard Regeneration

Run from `/Users/bentaylor/Code/CodeLikeMe/expert_developer`:

```sh
rtk python3 tools/docx/build_docx.py --all --clean --brand veox
rtk python3 tools/docx/render_docx_qa.py --all --clean
rtk python3 tools/docx/audit_docx.py --all --require-logo --no-pii --no-ocal-arm
```

Generated DOCX files are written to `docx/`, preserving source subdirectories.
QA render outputs are written to `docx_qa/`.

## Formatting System

The builder uses a compact monochrome VEOX style:

- US Letter portrait
- Profile-specific margins
- Arial-compatible font family
- Black, graphite, white, and restrained gray fills
- Embedded VEOX wordmark or masthead
- Running header and footer with page numbers
- Real Word heading styles
- Real Word bullet and numbered list definitions
- Repeated table headers with explicit geometry
- Monospace shaded code blocks
- Compact legal mode for `statement_of_work_agent_first_training.md` so the
  generated SOW DOCX renders to two pages.

The goal is a professional, editable Word document that remains practical for
workshop materials and internal client handoff.

## Improvement Guidance

Future agents can improve the pipeline by:

- Adding richer inline Markdown support.
- Adding automatic table width heuristics by content class.
- Adding per-document metadata.
- Adding more profiles to `docx_manifest.json` for new handout archetypes.
- Adding richer form controls for fillable workbook sections.

When improving the converter:

- Preserve no-external-dependency behavior unless the user approves a package
  dependency.
- Keep VEOX assets sourced from `assets/brand/`.
- Keep generated outputs out of `tools/`.
- Render QA representative outputs after changes.
- Run privacy and OCAL safety scans from the package root.
