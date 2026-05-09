# Build Receipt

Date: 2026-05-08
Last updated: 2026-05-08 after LaTeX/PDF refresh

## Current Pass

The three maintained LaTeX sources were refreshed so the client-facing PDFs
match the ZYAL-first Markdown package:

- `syllabus_2_day.tex`
- `executive_sprint_3hr.tex`
- `statement_of_work_agent_first_training.tex`

Validation completed in this pass:

- LaTeX rebuilds succeeded for all three PDFs.
- `build/syllabus_2_day.pdf`: 8 pages.
- `build/executive_sprint_3hr.pdf`: 4 pages.
- `build/statement_of_work_agent_first_training.pdf`: 2 pages.
- `build/agent_first_engineering_sprint.pdf` refreshed as the syllabus alias.
- Stale OCAL-era LaTeX phrases scan passed.
- Live agent-arm sentinel scan passed.
- `build/` cleanup left PDF artifacts only.

## Commands Run

Brand assets copied:

```sh
rtk proxy mkdir -p /Users/bentaylor/Code/CodeLikeMe/expert_developer/assets/brand
rtk proxy cp /Users/bentaylor/Code/bridge/Branding_Assets/veox_logo_full.png /Users/bentaylor/Code/CodeLikeMe/expert_developer/assets/brand/veox_logo_full.png
rtk proxy cp /Users/bentaylor/Code/bridge/Branding_Assets/veox_logo_whitebg.png /Users/bentaylor/Code/CodeLikeMe/expert_developer/assets/brand/veox_logo_whitebg.png
```

DOCX generation, audit, and render QA:

```sh
rtk proxy python3 tools/docx/build_docx.py --all --clean --brand veox
rtk proxy python3 tools/docx/audit_docx.py --all --require-logo --no-pii --no-agent-arm
rtk proxy python3 tools/docx/render_docx_qa.py --all --clean
```

PDF builds:

```sh
rtk latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build syllabus_2_day.tex
rtk latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build executive_sprint_3hr.tex
rtk latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build statement_of_work_agent_first_training.tex
rtk cp build/syllabus_2_day.pdf build/agent_first_engineering_sprint.pdf
rtk rm -f build/*.aux build/*.fdb_latexmk build/*.fls build/*.log build/*.out build/*.toc
```

Survey row count:

```sh
rtk proxy python3 - <<'PY'
import csv
p='/Users/bentaylor/Code/CodeLikeMe/expert_developer/survey/master_code.csv'
rows=list(csv.DictReader(open(p, newline='', encoding='utf-8-sig')))
assert len(rows)==257, len(rows)
print('survey rows ok', len(rows))
PY
```

Privacy, agent-arm, and generated-zone scans:

```sh
rtk proxy rg -n '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' /Users/bentaylor/Code/CodeLikeMe/expert_developer --glob '!survey/master_code.csv' --glob '!docx/**' --glob '!docx_qa/**'
rtk proxy rg -n '(OCAL|ZYAL)_ARM[[:space:]]+RUN_FOREVER' /Users/bentaylor/Code/CodeLikeMe/expert_developer
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/build -type f ! -name '*.pdf' -print
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx -type f ! -name '*.docx' -print
```

Page counts and logo spot checks:

```sh
rtk pdfinfo build/syllabus_2_day.pdf
rtk pdfinfo build/executive_sprint_3hr.pdf
rtk pdfinfo build/statement_of_work_agent_first_training.pdf
rtk proxy pdfinfo /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx_qa/statement_of_work_agent_first_training/statement_of_work_agent_first_training.pdf | rg '^Pages:'
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx -type f -name '*.docx' | wc -l
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx_qa -type f -name '*.pdf' | wc -l
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx_qa -maxdepth 1 -type f -name 'contact_sheet_*.png' | wc -l
```

PDF refresh validation:

```sh
rtk rg -n "OCAL preview runbook|OCAL long-running|OCAL guarded|lab_04_ocal|From Vibe Coding to Evidence-Carrying Velocity" *.tex
rtk rg -n "(OCAL|ZYAL)_ARM[[:space:]]+RUN_FOREVER" . --glob '!../OCAL.md'
rtk proxy find build -maxdepth 1 -type f ! -name '*.pdf' -print
rtk proxy sh -c 'pdftotext build/syllabus_2_day.pdf - | rg -n "OCAL preview runbook|OCAL long-running|OCAL guarded|lab_04_ocal|From Vibe Coding to Evidence-Carrying Velocity"'
rtk proxy sh -c 'pdftotext build/executive_sprint_3hr.pdf - | rg -n "OCAL preview runbook|OCAL long-running|OCAL guarded|From Vibe Coding to Evidence-Carrying Velocity"'
rtk proxy sh -c 'pdftotext build/statement_of_work_agent_first_training.pdf - | rg -n "ZYAL preview runbook|Jepson Taylor|Chris Brousseau|US [$]30,000"'
rtk git status --short
```

## Results

| Check | Result |
| --- | --- |
| Survey row count | Passed, 257 rows |
| Email-pattern scan outside source CSV and generated DOCX/QA | Passed, no matches |
| Agent-arm live-sentinel scan | Passed, no matches |
| DOCX audit | Passed, 49 DOCX files audited |
| Embedded VEOX logo media | Passed, every DOCX contains `word/media/veox_logo_full.png` |
| DOCX regeneration | Passed, 49 DOCX files |
| DOCX render QA | Passed, 49 DOCX files rendered to QA PDFs/PNGs |
| DOCX contact sheets | Passed, 5 contact sheets generated |
| Two-day syllabus PDF | Passed, refreshed ZYAL-first build, 8 pages |
| Executive sprint PDF | Passed, refreshed ZYAL-first build, 4 pages |
| SOW PDF | Passed, refreshed ZYAL-first build, 2 pages |
| SOW DOCX render | Historical pre-refresh result, 2 pages |
| Build directory policy | Passed, generated PDFs only |
| DOCX directory policy | Passed, generated DOCX files only |
| Stale OCAL-era phrase scan in `.tex` sources | Passed, no matches |
| Stale OCAL-era phrase scan in refreshed syllabus/executive PDFs | Passed, no matches |
| SOW PDF content spot check | Passed, includes ZYAL preview runbook, Jepson Taylor, Chris Brousseau, and US $30,000 |

## Generated Artifacts

| Artifact | Purpose |
| --- | --- |
| `build/syllabus_2_day.pdf` | Two-day engineering sprint PDF |
| `build/agent_first_engineering_sprint.pdf` | Alias PDF for the two-day sprint |
| `build/executive_sprint_3hr.pdf` | Executive sprint PDF |
| `build/statement_of_work_agent_first_training.pdf` | Two-page SOW PDF |
| `docx/**/*.docx` | VEOX-branded Word versions of all Markdown documents |
| `docx_qa/**/*.pdf` and `docx_qa/**/*.png` | Render QA artifacts for DOCX review |
| `docx_qa/contact_sheet_*.png` | Visual overview sheets for generated DOCX pages |

## Notes

- The exact logo files requested were not present in `/Users/bentaylor/Desktop`
  or `/Users/bentaylor/Downloads`; matching usable VEOX assets were found in
  `/Users/bentaylor/Code/bridge/Branding_Assets/` and copied into
  `assets/brand/`.
- The SOW is a business/legal draft and should be reviewed by counsel before
  signature.
- `docx_qa/` artifacts are verification outputs, not client-facing source of
  truth.
- `rtk find build -maxdepth 1 -type f ! -name '*.pdf' -print` was rejected by
  the `rtk` wrapper because of compound predicates, so the build-directory
  policy check was rerun as `rtk proxy find build -maxdepth 1 -type f ! -name
  '*.pdf' -print`.
