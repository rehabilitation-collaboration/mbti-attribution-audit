# What Was Administered? An Attribution Audit of Retrievable Papers Naming the MBTI

**This paper has been corrected (December 2026).** The first version, posted on SSRN on
29 August 2026 (abstract 7362820), misdescribed how the study was done. Its main result,
17 of 27 works, is unchanged. The corrected paper is `v2/paper/manuscript.pdf`, with a
Correction Notice on its first page, and `CORRECTIONS.md` lists every corrected item.
The first version is kept under the tag `v1.0-as-posted`.

The study asks which instrument was used in journal articles that name the Myers-Briggs
Type Indicator (MBTI) and contain a 16Personalities word form. A count added after the
results were known asks how many of them presented the vendor's test or
its content as the MBTI.

## Recount the results

The published data are enough; nothing is downloaded. From the repository root:

```
python -I v2/run.py                  # standard library only; writes v2/results/results.json
python -I v2/tests/test_core.py
pip install -r v2/requirements.txt   # only for the figure and the PDF
python -I v2/report.py
python -I v2/paper/build.py
```

`v2/README.md` describes the inputs and the checks.

## Files

| Where | What |
|---|---|
| `v2/` | analysis, tables, figure and text of the corrected version |
| `data/classification.csv` | the codes of each work by both coders, the final codes and the published quotations |
| `data/adjudications.csv`, `data/discharged.csv` | the author's 31 rulings, and the 35 uncertain works left unchanged |
| `data/agreement.csv` | agreement between the coders |
| `data/corpus.csv`, `data/query_log.json`, `data/fulltext_log.csv` | records found, searches, and where each text was retrieved |
| `data/gap_check.json` | three searches on earlier work; one of them is on this question |
| `data/coding_protocol.md`, `data/coder_brief*.md` | the protocol with its change log, and the instructions to the coders |
| `src/`, `tests/`, `figures/`, `output/`, `manuscript.md` | scripts, tests, figures and text of the first version |
| `provenance/` | address, date and checksum of third-party documents that are not redistributed |

## The files of the first version

`data/`, `figures/`, `output/`, `manuscript.md` and the scripts are kept as the record of the
first version, except that the contact address in `src/build_corpus.py` and
`src/fetch_fulltext.py` was replaced in December 2026. They contain statements that
`CORRECTIONS.md` corrects. In particular:

- The protocol, `data/boundary_notes.md` and `data/results.json` call the 4.7% of retrieved
  texts without a word form an upper bound on search errors. It is not a bound, because 35
  works were never retrieved.
- The protocol's change log says that C2 covers a quarter of the coded works. It covers 24
  of 61 (39%).
- The change log calls the extension of the flags to the vendor's content the one amendment that
  raised a rate. The same amendment also opened the list of words for C3 and let a flag rest on several
  sentences.
- Section 9 of the protocol says that each coder received only the protocol and the full text. In
  the first round, claude-sonnet-5 opened its own codes of another work in 27 of 60 runs.
- The entries of 20 and 22 August 2026 in the protocol's change log say that the distribution of
  instrument codes had not been computed. A model had tallied it on 19 August 2026.
- The searches used four word forms: `16personalities`, `16 Personalities`,
  `16personalities.com` and `NERIS Type Explorer`.

`src/build_corpus.py` and `src/fetch_fulltext.py` search and download again and overwrite
files in `data/`. They are not needed to recount the results, and the databases have changed
since 19 August 2026.

## Licence

The code is under the MIT licence in `LICENSE`. The text, tables and figures of the paper are
under CC BY 4.0. Third-party material is quoted in short excerpts and not redistributed.
