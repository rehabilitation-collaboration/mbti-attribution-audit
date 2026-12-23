# v2: the corrected version

No work was added, recoded or ruled on again. `run.py` recounts the results from the data
published with the first version. The tables, the figure and the numbers in the text are made
from its output, `results/results.json`. Table 3 is typed in `report.py` from the protocol.

## Inputs

- `data/classification.csv`, `data/fulltext_log.csv`, `data/adjudications.csv`,
  `data/discharged.csv`, `data/corpus.csv` and `data/query_log.json`, unchanged.
- `audit_lists.tsv`: the works that the audit of December 2026 singled out, with the reason for
  each. AI models drew up these lists from the retrieved texts, the published quotations or the
  protocol, without a second independent coding. The main counts do not use them.
  - Two works are not in `content_only_c1` although their published quotations show only the
    vendor's content (10.2174/1874210601711010109 and 10.26425/1816-4277-2025-1-5-14). One coder
    rested C1 on that content, and the other on the name of the test.
  - `unnamed_lists_vendor_page` and `reference_list_only` are different sets of three articles.
    Two articles are in both. 10.54254/2753-7064/7/20230899 cites the vendor also in its text, and
    10.30574/ijsra.2024.11.1.0297 names another source for its form.
- `first_round.csv`: the flags C1 to C3 and R4 (psychometric figures) of both coders in the first round, before the rules were
  amended, taken from `data/classification.csv` at commit dff6394 of this repository.
- `session_checks.json`: counts from the records of the coding sessions, which are not
  published.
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

The main count uses the published final codes (`all.any_flag`, `all.flags`), set under the rules
in section 6 of the protocol. Those rules set C1 also where a work presents the vendor's type
names, role groups or fifth letter as the MBTI's, and C2 also where a work that named the two as
one traces the MBTI to Jung alone (`jung_only_c2` in `audit_lists.tsv`).

## The checks in Table 2

| Key in `results.json` | What changes |
|---|---|
| `conference_added` | conference papers and abstracts join the journal articles (planned, S1) |
| `reference_only_low`, `reference_only_high` | articles coded (c) that name the vendor only in the reference list count as using its test (found in the audit). Low: the one whose text neither cites the entry nor names another source for its form. High: all three. This is wider than S3 of the protocol, which covers works that never say what people completed |
| `abstracts_out` | four works whose retrieved text is only an abstract are left out (S6, added before coding): two conference abstracts and two repository pages |
| `narrow_flags` | flags count only where the work names the vendor somewhere (S7, added after the first round of coding, present form after the second) |
| `first_round_both`, `first_round_either` | the flags of the first round, works flagged by both coders or by at least one, before the rules were amended and before any ruling |
| `content_only_out` | nine C1 flags and one C2 flag that rest only on the vendor's content do not count |
| `vendor_not_named_out` | six works that never name the vendor are left out |
| `refused_403_out`, `refused_any_out` | works fetched elsewhere after HTTP 403, or after 403 or 404, are left out (the second is in `results.json` only) |
| `supplied_out` | works whose answer the coders were given before coding are left out: two for the instrument code, three for the flags. Works whose phrases the amended rules used as examples stay in, such as 10.17721/bsp.2021.1(13).10 ("a variant in the MBTI family") |
| `off_site_not_a` | three works in which people did not answer on the vendor's website do not count as using its test |
| `same_study_once` | one study published as a chapter and as an article counts once |
| `unretrieved_none_a`, `unretrieved_all_a` | all 14 unretrieved journal articles are eligible, and none or all used the vendor's test |

S2 and S5 of the protocol gave no result. The text of the one work under S2 could not be
retrieved. The one work under S5 was counted in the search but never added to `data/corpus.csv`.
S3 and S4 (OpenAlex alone) give the same counts as the main analysis: no journal article fits the
rule of S3 (`c-vendor-cited-only`), and every coded work is in OpenAlex.

Three retrieved texts had no word form. For two of them, 10.3311/ope.516 and an OhioLINK record,
what was retrieved may not be the article (`data/boundary_notes.md`).
