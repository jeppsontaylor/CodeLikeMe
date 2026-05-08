# Build Receipt

Date: 2026-05-08
Last updated: 2026-05-08 12:56 MDT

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
rtk proxy python3 tools/docx/audit_docx.py --all --require-logo --no-pii --no-ocal-arm
rtk proxy python3 tools/docx/render_docx_qa.py --all --clean
```

PDF builds:

```sh
rtk proxy latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/Users/bentaylor/Code/CodeLikeMe/expert_developer/build /Users/bentaylor/Code/CodeLikeMe/expert_developer/syllabus_2_day.tex /Users/bentaylor/Code/CodeLikeMe/expert_developer/executive_sprint_3hr.tex /Users/bentaylor/Code/CodeLikeMe/expert_developer/statement_of_work_agent_first_training.tex
rtk proxy latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=/Users/bentaylor/Code/CodeLikeMe/expert_developer/build /Users/bentaylor/Code/CodeLikeMe/expert_developer/statement_of_work_agent_first_training.tex
rtk proxy cp /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/syllabus_2_day.pdf /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/agent_first_engineering_sprint.pdf
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/build -type f ! -name '*.pdf' -delete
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

Privacy, OCAL, and generated-zone scans:

```sh
rtk proxy rg -n '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}' /Users/bentaylor/Code/CodeLikeMe/expert_developer --glob '!survey/master_code.csv' --glob '!docx/**' --glob '!docx_qa/**'
rtk proxy rg -n 'OCAL_ARM[[:space:]]+RUN_FOREVER' /Users/bentaylor/Code/CodeLikeMe/expert_developer
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/build -type f ! -name '*.pdf' -print
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx -type f ! -name '*.docx' -print
```

Page counts and logo spot checks:

```sh
rtk proxy pdfinfo /Users/bentaylor/Code/CodeLikeMe/expert_developer/build/statement_of_work_agent_first_training.pdf | rg '^Pages:'
rtk proxy pdfinfo /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx_qa/statement_of_work_agent_first_training/statement_of_work_agent_first_training.pdf | rg '^Pages:'
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx -type f -name '*.docx' | wc -l
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx_qa -type f -name '*.pdf' | wc -l
rtk proxy find /Users/bentaylor/Code/CodeLikeMe/expert_developer/docx_qa -maxdepth 1 -type f -name 'contact_sheet_*.png' | wc -l
```

## Results

| Check | Result |
| --- | --- |
| Survey row count | Passed, 257 rows |
| Email-pattern scan outside source CSV and generated DOCX/QA | Passed, no matches |
| OCAL live-arming sentinel scan | Passed, no matches |
| DOCX audit | Passed, 31 DOCX files audited |
| Embedded VEOX logo media | Passed, every DOCX contains `word/media/veox_logo_full.png` |
| DOCX generation | Passed, 31 DOCX files |
| DOCX render QA | Passed, 31 DOCX files rendered to QA PDFs/PNGs |
| DOCX contact sheets | Passed, 4 contact sheets generated and visually reviewed |
| Two-day syllabus PDF | Built, 11 pages |
| Executive sprint PDF | Built, 7 pages |
| SOW PDF | Built, 2 pages |
| SOW DOCX render | Passed, 2 pages |
| Build directory policy | Passed, generated PDFs only |
| DOCX directory policy | Passed, generated DOCX files only |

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
