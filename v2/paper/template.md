# What Was Administered? An Attribution Audit of Retrievable Papers Naming the MBTI

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Correction Notice

Date of this notice: 18 December 2026.

This version corrects the one posted on SSRN on 29 August 2026 (abstract 7362820). An audit in December 2026 found that the paper misdescribed how the study was done. The main result, {{main.a.k|n}} of {{main.a.n|n}} works, is unchanged. The first version said that publishers' refusals were not circumvented. In fact, {{conduct.refused_403|n}} refused works were fetched from other open sources and counted. It said that the initial protocol set all seven sensitivity analyses, but two were added later. An AI model that also served as a coder wrote the protocol. The author's rulings rested partly on extracts, not full texts. Of {{conduct.codes.set|n}} codes set, {{conduct.codes.not_quoted|n}} have no published quotation. Counted more strictly, the share of works with any flag falls from {{all.any_flag.p|pct1}}% to {{checks.content_only_out.m2.p|pct1}}%. The text was rewritten, and CORRECTIONS.md in the repository lists every corrected item.

End of Notice.

## Abstract

Background: The Myers-Briggs Type Indicator (MBTI) is a published, licensed instrument. 16Personalities is a free website whose test returns similar four-letter codes. Its operator (the vendor) says not to treat them as interchangeable.

Methods: OpenAlex and Europe PMC were searched on 19 August 2026 for works from 2015 that name the MBTI in the title or abstract and contain a 16Personalities word form in the full text. Two language models coded each retrieved work, and the author ruled on most disagreements. The main analysis covered journal articles in which people completed an instrument.

Results: Of {{flow.works|n}} works found, {{flow.coded|n}} were coded and {{main.a.n|n}} entered the main analysis. The vendor's test was used in {{main.a.k|n}} ({{main.a.p|pct1}}%, 95% CI {{main.a.lo|pct1}} to {{main.a.hi|pct1}}), a published MBTI form in {{main.b.k|n}}, and another or unidentifiable instrument in {{main.c.k|n}}. If none of the {{flow.journal_not_retrieved|n}} unretrieved journal articles used the vendor's test, the share would be {{checks.unretrieved_none_a.m1.p|pct1}}%. In an unplanned count, {{main.a_named_mbti.k|n}} of the {{main.a_named_mbti.n|n}} named the vendor's test as the MBTI. Among all coded works, {{all.any_flag.k|n}} ({{all.any_flag.p|pct1}}%) equated the two, derived the test from the MBTI or gave it the standing of a published instrument. A stricter count gave {{checks.content_only_out.m2.k|n}} ({{checks.content_only_out.m2.p|pct1}}%).

Conclusions: In this selected set, journal articles that gave people an instrument mostly used the vendor's test, and most of those named it as the MBTI. The share does not describe MBTI papers in general. Papers should state a test's publisher, version and web address.

Keywords: Myers-Briggs Type Indicator; 16Personalities; personality assessment; attribution; research reporting.

## Introduction

Papers in many fields report that participants took the Myers-Briggs Type Indicator (MBTI). The MBTI is a published instrument with printed forms, a manual and licensing conditions. A statement that the MBTI was administered is therefore a claim about which instrument was used, and it can be checked.

A second test now returns similar output. 16Personalities is a free website run by NERIS Analytics Limited, called the vendor here. Its test, the NERIS Type Explorer, gives a four-letter code with a fifth letter. The vendor's guidance page says: "Do not treat 16Personalities and MBTI as interchangeable" [1]. Its framework page says that it uses "the acronym format introduced by Myers-Briggs" but has "not incorporated Jungian concepts such as cognitive functions" [2]. The vendor thus denies that the two are the same. These two pages do not state whether its test was derived from the MBTI.

The two can be confused in print. One article names MBTI dimensions in its title, while its methods describe the NERIS Type Explorer on the 16Personalities website [3]. Related errors are known for citations. An audit of general science journals found that 25% of the citations checked had errors [4]. A commentary that criticised a quality scale was mostly cited as if it supported the scale [5]. We found no earlier audit of whether papers that name the MBTI used it. That search was limited to three queries of one database on 22 August 2026.

We asked which instrument was used in journal articles that name the MBTI, contain a 16Personalities word form and gave people an instrument. We also asked whether they named that instrument as the MBTI.

## Methods

### Design and works

This is a cross-sectional audit of published works. It was not registered. We searched OpenAlex and Europe PMC on 19 August 2026 for works published from 1 January 2015. A work had to name the MBTI in its title or abstract. Its full text had to contain one of four word forms: 16personalities, 16 Personalities, 16personalities.com or NERIS Type Explorer. Records with the same DOI or the same title were merged into one work. No language was excluded.

OpenAlex can search the full text only of works whose text it holds. On 17 December 2026 it held the text of {{index.with_full_text|n}} of the {{index.works|n}} works that name the MBTI. The gap between the works found and all MBTI works is therefore not a rate of use.

Texts were downloaded by a script, and texts under 3,000 characters were treated as not retrieved. When one address failed, the script tried other open addresses of the same work. For {{conduct.refused_403|n}} coded works the first address refused access (HTTP 403), and the text came from PubMed Central, arXiv or EconStor. For {{conduct.refused_404|n}} more, the first address was not found (HTTP 404). Retrieved texts without a word form were left out. The word forms were matched as strings, so the set includes {{audit_lists.vendor_not_named|n}} works that use "16 personalities" only for the sixteen MBTI types and never name the vendor.

### Coding

Each work first received one code for the source of its type data. The codes were people who completed an instrument for the study, existing data, a language model, or no type data. Works in the first group then received one instrument code: (a) the vendor's test, with no published MBTI form identifiable; (b) a published MBTI form; or (c) another instrument, or one described too incompletely to identify. A work that cited a vendor page only in its reference list was coded (c).

Three flags recorded what any coded work said about the vendor's test or content. C1 was set when the two were named as one instrument. C2 was set when the vendor's test was said to come from the MBTI or its authors. C3 was set when the test was given the standing of a published instrument, such as "validated". Only C1 contradicts what the vendor says. C2 and C3 count statements, and we did not judge whether they are true. A further flag marked works that cite a vendor page for a psychometric figure.

Two language models from Anthropic, claude-sonnet-5 and claude-opus-5, coded every work separately from the protocol and the full text. The protocol was written by claude-opus-5 on the author's instruction. It gave the expected codes of three works, one of them in the main analysis, and quoted a sentence from another work in the main analysis as an example of code (a). After the first round, the rules for the flags were amended twice, and C1 to C3 were coded again each time for all works. The codes for data source and instrument were kept, except that one coder recoded one work.

The two coders differed on {{conduct.split_items|n}} items. The author ruled on {{conduct.ruled|n}} of them and left {{conduct.split_not_ruled|n}} open: two descriptive labels and four entries of a field that is not used here. The author was not blinded and read some works in full. Other rulings rested on extracts and on rulings proposed by a model. For {{conduct.short_reasons|n}} of the {{conduct.ruled|n}} rulings, the recorded reason is 10 characters or fewer. A further {{conduct.read_unchanged|n}} works that a coder had marked as uncertain were left unchanged in the same way. Of the {{conduct.codes.set|n}} codes and flags set, {{conduct.codes.quoted|n}} have a quotation in the published table and {{conduct.codes.not_quoted|n}} do not.

### Measures and analysis

Two measures were planned. The first was the distribution of instrument codes among journal articles in which people completed an instrument. Journal articles were identified from database metadata, which does not show peer review. The second, among all coded works, was the share with any of C1 to C3 and the share citing the vendor for a psychometric figure. The count of C1 by instrument code was not planned. It was added on 25 August 2026, after all results were known.

Shares have Wilson 95% confidence intervals (CI). They describe the uncertainty for further works that the same procedure would yield, if works were independent. Agreement between the coders was measured with Cohen's kappa.

The initial protocol listed five sensitivity analyses. A sixth, leaving out conference abstracts, was added before coding. A seventh, a narrow reading of the flags, was added after both coders had finished the first round. By then a model had tallied the instrument codes, and the author had been told that this tally existed but not what it showed. Both amendments of the flags and four reporting rules also came after this tally.

For this version no work was added, recoded or ruled on again. The counts were recomputed from the published table. After the audit had shown their results, we added checks for the problems it found; Table 2 marks them. The report follows the STROBE statement where it applies to documents [6].

## Results

The searches returned {{flow.records|n}} records of {{flow.works|n}} works (Figure 1). Full text was retrieved for {{flow.retrieved|n}}, and {{flow.coded|n}} were coded. Of these, {{all.gate.E1|n}} gave people an instrument, {{all.gate.E2|n}} used existing data, {{all.gate.E3|n}} tested a language model and {{all.gate.E4|n}} had no type data. The main analysis covers the {{main.a.n|n}} journal articles among the first group. Of these, {{main.since_2022|n}} were published in 2022 or later.

The vendor's test was used in {{main.a.k|n}} of the {{main.a.n|n}} articles ({{main.a.p|pct1}}%, 95% CI {{main.a.lo|pct1}} to {{main.a.hi|pct1}}; Table 1). In {{audit_lists.off_vendor_site|n}} of these, people did not answer on the vendor's website. One article built a test with the vendor's questions, and the other included the vendor's test in its own web questionnaire. One article used a published MBTI form. Among the {{main.c.k|n}} others, {{main.c_sublabels.c-unnamed|n}} named only the MBTI, without a form, publisher, version or address. The remaining five used the Keirsey Temperament Classifier, items by the authors, a test on another website, a form credited to a physician, and a test of cognitive functions.

In the unplanned count, {{main.a_named_mbti.k|n}} of the {{main.a_named_mbti.n|n}} articles that used the vendor's test named it as the MBTI. Of the other {{main.a_not_c1.n|n}}, {{main.a_not_c1.c2|n}} said that the test was based on the MBTI or its types. One gave it only the standing of a published instrument, and one carried no flag. Some difference between the two tests was noted in {{main.a.states_distinction|n}} of the {{main.a.k|n}}.

Of all {{flow.coded|n}} coded works, {{all.any_flag.k|n}} ({{all.any_flag.p|pct1}}%, {{all.any_flag.lo|pct1}} to {{all.any_flag.hi|pct1}}) carried at least one flag: C1 in {{all.flags.c1|n}}, C2 in {{all.flags.c2|n}} and C3 in {{all.flags.c3|n}}. In {{audit_lists.content_only_c1|n}} works, C1 rested only on the vendor's type names, role groups or fifth letter placed under the MBTI's name. Without these, {{checks.content_only_out.m2.k|n}} works ({{checks.content_only_out.m2.p|pct1}}%, {{checks.content_only_out.m2.lo|pct1}} to {{checks.content_only_out.m2.hi|pct1}}) carried a flag. In {{all.c2_from_jung_only|n}} of the {{all.flags.c2|n}} works with C2, the quoted text traces the MBTI only to Jung and does not mention Myers or Briggs as its source. A vendor page was cited for a psychometric figure in {{all.psychometrics.k|n}} works ({{all.psychometrics.p|pct1}}%, {{all.psychometrics.lo|pct1}} to {{all.psychometrics.hi|pct1}}).

With one check applied at a time, the share of the vendor's test ranged from {{single_range.low|pct1}}% to {{single_range.high|pct1}}% (Table 2). Under every combination of six corrections, which the repository lists, the share stayed above half ({{combined.low.p|pct1}}% to {{combined.high.p|pct1}}%). The unretrieved works could change this. If all {{flow.journal_not_retrieved|n}} unretrieved journal articles had given people an instrument and none had used the vendor's test, the share would be {{checks.unretrieved_none_a.m1.p|pct1}}%.

Kappa was {{conduct.kappa.gate|r2}} for the source of the type data and {{conduct.kappa.instrument|r2}} for the instrument code. It was {{conduct.kappa.c1|r2}}, {{conduct.kappa.c2|r2}} and {{conduct.kappa.c3|r2}} for C1, C2 and C3 in the final round. A field for other look-alike tests had a kappa of {{conduct.kappa.third_party_conflation|r2}} and is not used here.

## Discussion

Among the retrieved journal articles in this set that gave people an instrument, more than half used the vendor's test. Most of those named it as the MBTI. This matters for anyone who pools their results with those of a published MBTI form, because the two tests differ by the vendor's own account [1,2]. We did not study why authors used the test or what they knew about it.

Many of the other articles did not say enough to tell which instrument was used. In 2011, a review of survey research found limited guidance and no consensus on reporting [7]. A consensus checklist for survey studies, published in 2021, asks authors to give the number and names of the instruments used [8]. Our results suggest that a name alone is not enough when a free test shares the codes of a licensed one. The publisher, the version or date of access, and the web address would settle the question.

This study has five main limitations. First, the set was built from works that contain a 16Personalities word form. This selects papers likely to have used the vendor's test, so the share is probably higher than among all MBTI papers, by an amount we cannot estimate. Second, {{flow.not_retrieved|n}} of the {{flow.works|n}} works, including {{flow.journal_not_retrieved|n}} journal articles, could not be retrieved. The direction of any bias is unknown, and the extreme cases are in Table 2. Third, both coders were models from one company, and one of them had written the protocol. Their agreement shows that the reading is stable, not that it is right, and it is likely to be higher than between independent readers. One author who was not blinded made all rulings. Fourth, the rules for the flags changed after coding had begun, and the checks in Table 2 from the audit were chosen with the results known. The share of works with any flag depends on how widely C1 is read. The instrument codes did not change under the amendments. Fifth, the vendor's pages were read in 2026, and earlier versions were not examined. A work that named the test as the MBTI contradicts the vendor's present account, which may not have been available when the work was written.

In this set, journal articles that gave people an instrument mostly used the vendor's test, and most of those named it as the MBTI. The name of a test alone does not show what was administered, so papers should also state its publisher, version and web address.

## Declarations

**Research conduct and use of AI:** The topic was the author's. Claude models (Anthropic) proposed the form of the question, wrote the protocol and the code, coded the works and drafted the first version. The first version was reviewed only by AI, five times by Claude models and eleven times by GPT (OpenAI). In December 2026 an audit by a ChatGPT agent and by the author with Claude found the errors listed in CORRECTIONS.md. Claude (Anthropic, Claude Opus 5.5) wrote the code and drafted the text of this version under the direction of the author, who made all decisions. No human peer review has taken place. The DOIs of the references were checked against Crossref on 17 December 2026.

**Ethics:** This study analysed published works and bibliographic records. It involved no human participants. It is not research involving human subjects as defined in the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022, 2023 and 2026), Chapter 1, Part 2. No ethics committee review was therefore sought. The study was conducted in accordance with the principles of the Declaration of Helsinki where applicable.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Software, Formal analysis, Investigation, Data curation, Writing - original draft, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines, and has no relationship with The Myers-Briggs Company or NERIS Analytics Limited.

**Funding:** This research received no external funding.

**Data and code availability:** The searches, the protocol with its amendments, the codes of each work, the rulings and the analysis code are at https://github.com/rehabilitation-collaboration/mbti-attribution-audit. The v2 folder holds the analysis of this version, and the tag v1.0-as-posted marks the first version. The full texts and the coders' raw output are not published because they contain text of the works. Bibliographic data came from OpenAlex and Europe PMC.

## References

1. 16Personalities. 16Personalities AI Reference. https://www.16personalities.com/for-ai (dated 11 June 2026; accessed 17 August 2026).
2. 16Personalities. Our Framework. https://www.16personalities.com/articles/our-theory (accessed 25 August 2026).
3. Bai L, Wang T, Tu J, Peng B, Wang Z. A study on the correlation between MBTI dimensions and driving behavior characteristics. Sci Rep. 2025;15:12021. doi:10.1038/s41598-025-91361-w
4. Smith N, Cumberledge A. Quotation errors in general science journals. Proc R Soc A. 2020;476(2242):20200538. doi:10.1098/rspa.2020.0538
5. Stang A, Jonas S, Poole C. Case study in major quotation errors: a critical commentary on the Newcastle-Ottawa scale. Eur J Epidemiol. 2018;33(11):1025-1031. doi:10.1007/s10654-018-0443-3
6. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X
7. Bennett C, Khangura S, Brehaut JC, Graham ID, Moher D, Potter BK, et al. Reporting guidelines for survey research: an analysis of published guidance and reporting practices. PLoS Med. 2011;8(8):e1001069. doi:10.1371/journal.pmed.1001069
8. Sharma A, Minh Duc NT, Luu Lam Thang T, Nam NH, Ng SJ, Abbas KS, et al. A consensus-based checklist for reporting of survey studies (CROSS). J Gen Intern Med. 2021;36(10):3179-3187. doi:10.1007/s11606-021-06737-1

## Tables and figures

**Table 1.** Instrument administered in the main analysis. CI, confidence interval. In the last row, all four works with flag C1 carry it only for the vendor's content, not for its test.

[[Table 1: ../results/table1.md]]

**Table 2.** How far the two planned measures move. Planned: listed in the initial protocol or added before coding. Audit: added in December 2026 with the results known. Two planned analyses gave no result, because the works they would add could not be retrieved. Another, OpenAlex alone, gives the same counts because every coded work is in OpenAlex.

[[Table 2: ../results/table2.md]]

**Figure 1.** Flow of works from the searches to the main analysis.

[[Figure 1: ../results/figure1.png]]
