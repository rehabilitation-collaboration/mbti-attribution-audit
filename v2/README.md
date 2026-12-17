# v2: the corrected version

No work was added, recoded or ruled on again. `run.py` recounts the results from the data
published with the first version. The tables, the figure and the numbers in the text are made
from its output, `results/results.json`.

## Inputs

- `data/classification.csv`, `data/fulltext_log.csv`, `data/adjudications.csv`,
  `data/discharged.csv`, `data/corpus.csv` and `data/query_log.json`, unchanged.
- `audit_lists.tsv`: the works that the audit of December 2026 singled out, with the reason for
  each. These lists rest on reading the retrieved texts or the published quotations.
- `index_check.json`: how many works that name the MBTI have searchable full text in OpenAlex,
  with the filter and the date.

## Run

From the repository root, with Python 3.14.3:

```
python -I v2/run.py
python -I v2/tests/test_core.py
python -I v2/report.py
python -I v2/paper/build.py
```

`run.py` and the tests need only the standard library. `report.py` and `build.py` need the
packages in `requirements.txt`.

## The checks in Table 2

| Key in `results.json` | What changes |
|---|---|
| `conference_added` | conference papers and abstracts join the journal articles (planned, S1) |
| `reference_only_low`, `reference_only_high` | works that mention the vendor only in the reference list count as using its test (planned, S3). Low: the one article whose text neither cites the entry nor names another source for its form. High: all three |
| `abstracts_out` | works whose retrieved text is a conference abstract are left out (S6, added before coding) |
| `narrow_flags` | flags count only where the work names the vendor somewhere (S7, added after the first round of coding) |
| `vendor_not_named_out` | six works that never name the vendor are left out |
| `content_only_out` | eight C1 flags that rest only on the vendor's type names, role groups or fifth letter do not count |
| `refused_403_out`, `refused_any_out` | works fetched elsewhere after HTTP 403, or after 403 or 404, are left out |
| `supplied_out` | two works whose expected code the coders were given are left out |
| `off_site_not_a` | two works in which people did not answer on the vendor's website do not count as using its test |
| `same_study_once` | one study published as a chapter and as an article counts once |
| `unretrieved_none_a`, `unretrieved_all_a` | all 14 unretrieved journal articles are eligible, and none or all used the vendor's test |

`combined` applies every combination of six corrections: `vendor_not_named_out`, works fetched
after a 403, works fetched after a 404, `supplied_out`, `reference_only_high` and `off_site_not_a`.

S2 and S5 of the protocol gave no result, because the works they would add could not be
retrieved. S4 (OpenAlex alone) gives the same counts as the main analysis.
