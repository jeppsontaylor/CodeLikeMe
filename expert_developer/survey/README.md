# Survey README

## Vision

The survey folder preserves the market signal behind the curriculum while
protecting respondent privacy. The copied CSV makes the analysis reproducible;
the public analysis turns that source into aggregate curriculum decisions.

Future agents should treat this folder as privacy-sensitive. The source CSV is
allowed to contain row-level data because it is the exact source copy, but that
data must not leak into public curriculum docs, PDFs, examples, or receipts.

## What This Folder Is

- A reproducible survey source and aggregate analysis.
- Evidence for curriculum weighting: executive operating model, repo standards,
  review debt, vibe-coding controls, and rollout governance.
- A private source zone for row-level survey data.

## What This Folder Is Not

- Not a public mailing list.
- Not a CRM export to use in training materials.
- Not a place to quote identifiable free-text answers.
- Not a source for participant testimonials unless separately consented.

## File Inventory

| File | Vision | What It Is | What It Is Not | Improvement Guidance |
| --- | --- | --- | --- | --- |
| `master_code.csv` | Reproducible private source. | Exact copied CSV with 257 rows, including row-level fields. | Not public curriculum content. | Do not edit manually. If source changes, replace from the authoritative source and recompute analysis. |
| `survey_analysis.md` | Public-safe market signal. | Aggregate counts, shares, criticality metrics, and curriculum implications. | Not row-level reporting. | Recompute with scripts or careful tabulation. Do not add emails, names, companies tied to people, or identifiable quotes. |

## Current Aggregate Findings

- Total responses: 257.
- Criticality answers: 251.
- Median criticality: 8.
- Average criticality: 7.35.
- Scores 8-10 among answered responses: 52.2%.
- Top topic: building the agent-first company, with 106 responses.

## Editing Rules for Future Agents

- Do not modify `master_code.csv` by hand.
- Do not include row-level examples in public docs.
- Do not quote free-text responses unless the user explicitly provides consent
  and scope.
- Prefer aggregate tables, percentages, and curriculum implications.
- If adding new survey-derived claims, document the computation method.

## Validation Expectations

Run from `expert_developer/`:

```sh
rtk python3 - <<'PY'
import csv
p='survey/master_code.csv'
rows=list(csv.DictReader(open(p, newline='', encoding='utf-8-sig')))
assert len(rows)==257, len(rows)
print('survey rows ok', len(rows))
PY
```

Run privacy scan from `expert_developer/`:

```sh
rtk rg -n "[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}" . --glob '!survey/master_code.csv'
```

Expected: no output.

