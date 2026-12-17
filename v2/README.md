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
  with both filters and the date.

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

## The flags

The published codes set C1 also where a work only puts the vendor's type names, role groups or
fifth letter under the MBTI's name, and C2 also where a work that named the two as one traces the
MBTI to Jung alone. The paper counts the flags without these (`content_only_c1` and
`jung_only_c2` in `audit_lists.tsv`).

| Key in `results.json` | What it counts |
|---|---|
| `all.plain`, `all.plain_flags` | the flags as the paper defines them (37 of 61 works) |
| `all.first_version_flags`, `all.published_codes` | the published codes as the first version counted them (44 of 61 works) |

## The checks in Table 2

| Key in `results.json` | What changes |
|---|---|
| `conference_added` | conference papers and abstracts join the journal articles (planned, S1) |
| `reference_only_low`, `reference_only_high` | articles that mention the vendor only in the reference list count as using its test (planned, S3; the three articles were found in the audit). Low: the one whose text neither cites the entry nor names another source for its form. High: all three |
| `abstracts_out` | works whose retrieved text is a conference abstract are left out (S6, added before coding) |
| `narrow_flags` | flags count only where the work names the vendor somewhere (S7, added after the first round of coding) |
| `vendor_not_named_out` | six works that never name the vendor are left out |
| `refused_403_out`, `refused_any_out` | works fetched elsewhere after HTTP 403, or after 403 or 404, are left out |
| `supplied_out` | works whose answer the coders were given are left out: two for the instrument code, four for the flags |
| `off_site_not_a` | three works in which people did not answer on the vendor's website do not count as using its test |
| `same_study_once` | one study published as a chapter and as an article counts once |
| `unretrieved_none_a`, `unretrieved_all_a` | all 14 unretrieved journal articles are eligible, and none or all used the vendor's test |

S2 and S5 of the protocol gave no result. The text of the one work under S2 could not be
retrieved. The one work under S5 was counted in the search but never added to `data/corpus.csv`.
S4 (OpenAlex alone) gives the same counts as the main analysis.
