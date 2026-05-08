# CodeLikeMe

This repository is the top-level workspace for CodeLikeMe agent-first
engineering curriculum and source references.

## Contents

- `expert_developer/`: VEOX-branded Agent-First Engineering curriculum package,
  including Markdown sources, PDFs, DOCX handouts, labs, templates, receipts,
  and build tooling.
- `OCAL.md`: read-only local source material used by the curriculum.
- `tips/`: prior curriculum notes and drafts used as source material.
- `AIMakerspace9/`, `Jankurai/`, and `JeRyu/`: tracked as Git submodules,
  because they are existing repositories with their own history and remotes.

## Privacy Note

The raw survey source file at `expert_developer/survey/master_code.csv` is
intentionally ignored because it may contain respondent PII. The public package
includes only aggregate survey analysis.

## Rebuild The VEOX Package

```sh
cd expert_developer
rtk proxy python3 tools/docx/build_docx.py --all --clean --brand veox
rtk proxy python3 tools/docx/audit_docx.py --all --require-logo --no-pii --no-ocal-arm
rtk proxy python3 tools/docx/render_docx_qa.py --all --clean
```

See `expert_developer/README.md` and `expert_developer/receipts/build_receipt.md`
for the full package map and verification history.
