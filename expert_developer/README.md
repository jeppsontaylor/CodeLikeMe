# Agent-First Engineering Sprint Curriculum Package

## Vision

This package is a complete commercial curriculum system for teaching senior
engineering teams and executives how to run agent-first software delivery at
high speed without losing proof, security, reviewability, context control, CI
discipline, release safety, or executive governance.

The package is built around one thesis: AI makes code generation cheaper, but
trusted software still requires evidence. The curriculum should always push
teams toward evidence-carrying velocity: small ownership-bounded changes,
least-privilege agents, routed proof lanes, receipts, merge witnesses, release
gates, and explicit stop conditions.

## What This Package Is

- A two-day elite engineering sprint.
- A three-hour executive sprint.
- An optional Day 3 impossible-project execution dojo.
- A participant workbook, instructor runbook, labs, templates, source notes,
  survey analysis, SOW, generated PDFs, and generated DOCX files.
- A source-grounded curriculum using local OCAL, Jankurai, JeRyu,
  AIMakerspace9, and prior tips material.
- A VEOX-branded document package using package-local logo assets under
  `assets/brand/`.
- A future-agent-friendly workspace where every artifact has a clear role,
  editing boundary, and validation expectation.

## What This Package Is Not

- Not a generic prompt-engineering workshop.
- Not a vendor-only demo for one agent tool.
- Not legal advice, security certification, or production implementation.
- Not a place to expose survey emails, names, raw free-text identities, secrets,
  customer data, or production credentials.
- Not a place to arm live long-running OCAL daemon examples in participant
  material.
- Not a replacement for counsel review of the SOW.

## Primary Deliverables

| Deliverable | Vision | What It Is | What It Is Not | Future-Agent Guidance |
| --- | --- | --- | --- | --- |
| `syllabus_2_day.md` | The core engineering curriculum. | Full two-day agenda, modules, exercises, outputs, OCAL safety section, Day 2 impossible-project flow. | Not a marketing brochure or exhaustive technical reference. | Improve by tightening module outcomes, adding better exercises, or aligning with new tool docs. Keep survey PII out and OCAL examples preview-only. |
| `syllabus_2_day.tex` | Print/PDF form of the engineering sprint. | Manually maintained LaTeX version of the two-day syllabus. | Not generated from Markdown automatically. | Keep semantically aligned with `syllabus_2_day.md`. Rebuild PDF after edits. |
| `executive_sprint_3hr.md` | Leadership operating model. | Three-hour executive session with strategy, governance, metrics, portfolio, and 30/60/90 action plan. | Not a technical lab manual. | Improve by making executive decisions clearer and updating tool landscape as market shifts. |
| `executive_sprint_3hr.tex` | Print/PDF form of the executive sprint. | LaTeX version of executive sprint. | Not the source of truth if Markdown diverges. | Keep aligned with `executive_sprint_3hr.md`. Rebuild PDF after edits. |
| `what_executives_need_to_know.md` | Executive briefing artifact. | Standalone briefing on speed reality, risks, metrics, governance, investment thesis, and board-level ask. | Not an implementation plan for engineers. | Strengthen with sharper board language, but keep it concise and risk-aware. |
| `optional_day_3_impossible_project_lab.md` | Execution bridge from training to real work. | Optional dojo plan for converting one hard project into bounded packets and receipts. | Not included in the base SOW unless separately added. | Keep entry conditions and stop conditions strong. Add packet examples only if they preserve disjoint write scopes. |
| `instructor_runbook.md` | Delivery control surface for instructors. | Room setup, delivery rhythm, checkpoints, safety escalations, OCAL guidance, receipts, handoff requirements. | Not participant-facing marketing copy. | Improve by adding facilitator scripts, timing notes, and common failure interventions. |
| `participant_workbook.md` | Participant operating notebook. | Worksheets for readiness, maturity, risks, repo baseline, context budget, permissions, proof lanes, witness, impossible-project intake, and handoff. | Not a finished repo standard. | Keep it fillable and practical. Avoid long explanations that crowd out participant work. |
| `statement_of_work_agent_first_training.md` | Commercial/legal wrapper for selling the training. | Two-page SOW content in Markdown with $30,000 fee, payment milestones, deliverables, exclusions, travel, IP, confidentiality, acceptance, signatures. | Not legal advice and not final without counsel review. | Update party names, participant cap, travel terms, and governing agreement. Keep fee structure explicit. |
| `statement_of_work_agent_first_training.tex` | Executable two-page SOW PDF source. | Compact LaTeX rendering of the SOW. | Not a richer contract than the Markdown. | Keep to two PDF pages. Rebuild and check page count after edits. |
| `source_notes.md` | Credibility and provenance ledger. | Source mapping from local and external docs to curriculum decisions. | Not an exhaustive bibliography. | Refresh external docs before delivery; note dates and uncertainty. |
| `assets/brand/README.md` | Brand reproducibility guide. | Explains where VEOX assets came from and how they are used in generated docs. | Not a complete brand system. | Replace assets only with official updated files and rerun DOCX/PDF QA. |
| `survey/survey_analysis.md` | Aggregate market signal. | Count-only survey analysis and curriculum implications. | Not a public dump of survey identities or free-text quotes. | Preserve aggregate-only rule. Recompute if source CSV changes. |
| `tools/docx/build_docx.py` | Reusable Word-document pipeline. | Manifest-driven, VEOX-branded Markdown-to-DOCX builder for package docs. | Not a full Markdown engine. | Keep generated outputs reproducible; render QA after edits. |
| `tools/docx/audit_docx.py` | Generated DOCX safety and brand checker. | Scans generated DOCX files for embedded logo media, public-doc PII, and live OCAL arm sentinels. | Not a visual QA replacement. | Run after every DOCX regeneration. |
| `tools/docx/render_docx_qa.py` | DOCX visual QA helper. | Renders DOCX files to PDFs and PNG pages through LibreOffice and `pdftoppm`. | Not a substitute for reading the content. | Use after every DOCX regeneration. |

## Folder READMEs

Future agents should read these before editing within a folder:

- `labs/README.md`
- `templates/README.md`
- `survey/README.md`
- `receipts/README.md`
- `tools/README.md`
- `tools/docx/README.md`

There is intentionally no `build/README.md`: `build/` is a generated-output
zone and should contain PDFs only.

## Generated Artifacts

| PDF | Source | Purpose |
| --- | --- | --- |
| `build/syllabus_2_day.pdf` | `syllabus_2_day.tex` | Two-day engineering sprint PDF. |
| `build/agent_first_engineering_sprint.pdf` | Copy of `syllabus_2_day.pdf` | Friendly filename for client delivery. |
| `build/executive_sprint_3hr.pdf` | `executive_sprint_3hr.tex` | Executive sprint PDF. |
| `build/statement_of_work_agent_first_training.pdf` | `statement_of_work_agent_first_training.tex` | Two-page SOW PDF. |

Generated DOCX files live under `docx/`, preserving source subdirectories. For
example, `labs/lab_01_repo_audit.md` becomes
`docx/labs/lab_01_repo_audit.docx`. Rendered DOCX QA outputs live under
`docx_qa/`.

## Editing Boundaries

| Path | Rule |
| --- | --- |
| `build/` | Generated PDFs only. Do not add source files or READMEs here. |
| `docx/` | Generated DOCX files only. Regenerate with `tools/docx/build_docx.py`. |
| `docx_qa/` | Generated DOCX render QA PDFs, PNGs, and contact sheets. Safe to delete and regenerate. |
| `assets/brand/` | Package-local VEOX brand inputs. Do not place generated files here. |
| `survey/master_code.csv` | Exact source copy. Do not manually edit, quote, redact in place, or reformat. |
| `survey/survey_analysis.md` | Aggregate-only analysis. No emails, names, companies tied to people, or row-level quotes. |
| `*.tex` | Manual PDF sources. Keep aligned with the matching Markdown. |
| `receipts/` | Durable handoff evidence. Update when commands, artifacts, or validations change. |
| `labs/` | Participant-facing, action-oriented labs. Keep safety rules explicit. |
| `templates/` | Fillable operating templates. Keep them reusable and sparse enough for live use. |

## Future-Agent Workflow

1. Read this README first.
2. Read the folder README for the area you will edit.
3. For curriculum changes, update Markdown first, then the matching LaTeX if a
   PDF exists.
4. Rebuild affected PDFs.
5. Run privacy and OCAL safety scans.
6. Update `receipts/build_receipt.md` and `receipts/status_log.md`.
7. Final handoff should list changed files, PDFs rebuilt, validations run, and
   known remaining risks.

## Build Commands

```sh
rtk latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/Users/bentaylor/Code/CodeLikeMe/expert_developer/build /Users/bentaylor/Code/CodeLikeMe/expert_developer/syllabus_2_day.tex
rtk latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/Users/bentaylor/Code/CodeLikeMe/expert_developer/build /Users/bentaylor/Code/CodeLikeMe/expert_developer/executive_sprint_3hr.tex
rtk latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/Users/bentaylor/Code/CodeLikeMe/expert_developer/build /Users/bentaylor/Code/CodeLikeMe/expert_developer/statement_of_work_agent_first_training.tex
rtk rm -f /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/*.aux /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/*.fdb_latexmk /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/*.fls /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/*.log /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/*.out /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/*.toc
rtk cp /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/syllabus_2_day.pdf /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/agent_first_engineering_sprint.pdf
```

## DOCX Commands

Run from `/Users/bentaylor/Code/CodeLikeMe/expert_developer`:

```sh
rtk python3 tools/docx/build_docx.py --all --clean --brand veox
rtk python3 tools/docx/render_docx_qa.py --all --clean
rtk python3 tools/docx/audit_docx.py --all --require-logo --no-pii --no-ocal-arm
```

The SOW DOCX uses a compact legal style so it renders to two pages, matching the
SOW requirement. The DOCX generator reads `tools/docx/docx_manifest.json` for
titles, profiles, and audience metadata.

## Validation Commands

Run from `/Users/bentaylor/Code/CodeLikeMe/expert_developer`:

```sh
rtk python3 - <<'PY'
import csv
p='survey/master_code.csv'
rows=list(csv.DictReader(open(p, newline='', encoding='utf-8-sig')))
assert len(rows)==257, len(rows)
print('survey rows ok', len(rows))
PY
```

```sh
rtk rg -n "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" . --glob '!survey/master_code.csv'
```

Expected: no output.

```sh
rtk rg -n "OCAL_ARM[[:space:]]+RUN_FOREVER" . --glob '!**/ocal_full_reference*'
```

Expected: no output.

```sh
rtk proxy find build -maxdepth 1 -type f ! -name '*.pdf' -print
```

Expected: no output.

```sh
rtk proxy find docx -type f ! -name '*.docx' -print
```

Expected: no output.

## Legal and Safety Notes

- The SOW is a well-structured draft, not legal advice.
- Counsel should review before sending for signature.
- Keep the base training fee at `$30,000` unless the business changes it:
  `$15,000` up front before travel is booked or commenced and `$15,000` on
  delivery.
- Do not include live production targets, secrets, or real armed daemon runs in
  core participant documents.
