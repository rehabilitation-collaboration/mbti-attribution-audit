# What Was Administered? An Attribution Audit of Retrievable Papers Naming the MBTI

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Correction Notice

Date of this notice: 18 December 2026.

This version corrects the one posted on SSRN on 29 August 2026 (abstract 7362820). The main result, 17 of 27 articles, is unchanged. An audit in December 2026 found errors in the account of the methods.

We withdraw one conclusion: that every judgement has a quotation and a reason readers can check. Of 254 judgements, 83 have no published quotation. For 22 of the author's 31 rulings, the reason is 10 characters or fewer.

One result is lower. The share of works linking 16Personalities to the MBTI in any of three ways falls from 72.1% to 60.7%. The first count used a rule widened after coding began.

Contrary to the first version, 4 texts refused by one website were taken from another, two of the seven planned checks came later, and an AI coder wrote the protocol.

The repository's CORRECTIONS.md lists every item.

End of Notice.

## Abstract

Background: The Myers-Briggs Type Indicator (MBTI) is a published, licensed instrument. 16Personalities is a free website whose test returns similar codes. Its operator (the vendor) says not to treat them as interchangeable.

Methods: We searched OpenAlex and Europe PMC on 19 August 2026 for works from 2015 with MBTI in title or abstract and a 16Personalities word form in full text. Two language models coded each retrieved work with a word form, and the author ruled on most disagreements. The main analysis covered journal articles that gave people an instrument.

Results: Of 99 works, 61 were coded and 27 entered the main analysis. The vendor's test was used in 17 (63.0%, 95% CI 44.2 to 78.5), a published MBTI form in 1, and another or unidentifiable instrument in 9. If all 14 unretrieved journal articles had given people an instrument and none the vendor's test, the share would be 41.5%. In an unplanned count, 13 of the 17 named the vendor's test as the MBTI. Of all coded works, 37 (60.7%) named the two as one, derived the vendor's test from the MBTI or gave it a published instrument's standing, and 2 (3.3%) cited the vendor for a psychometric figure.

Conclusions: In this selected set, the vendor's test was the most common instrument, and most articles using it called it the MBTI. The share does not describe all MBTI papers. Papers should state a test's publisher, version and web address.

Keywords: Myers-Briggs Type Indicator; 16Personalities; personality assessment; attribution; research reporting.

## Introduction

The Myers-Briggs Type Indicator (MBTI) is a published instrument with printed forms, a manual and licensing conditions. A statement that participants took the MBTI is therefore a claim about which instrument was used, and it can be checked.

A second test returns similar output. 16Personalities is a free website run by NERIS Analytics Limited, called the vendor here. Its test, the NERIS Type Explorer, gives a four-letter code with a fifth letter. The vendor's guidance page says: "Do not treat 16Personalities and MBTI as interchangeable" [1]. Its framework page says that it uses "the acronym format introduced by Myers-Briggs" but has "not incorporated Jungian concepts such as cognitive functions" [2]. These two pages do not say whether its test was derived from the MBTI.

The two can be confused in print. One article names MBTI dimensions in its title, while its methods describe the NERIS Type Explorer on the 16Personalities website [3]. Audits of citations have measured a similar mismatch, between a statement and the source cited for it. In one audit of general science journals, 25% of the citations checked had errors [4]. We know of no earlier audit of whether papers that name the MBTI used it. The repository holds the three OpenAlex searches of 22 August 2026 behind this statement.

We asked which instrument was used in journal articles that name the MBTI, contain a 16Personalities word form and gave people an instrument. After the results were known, we also counted how many of them named the vendor's test as the MBTI.

## Methods

### Design and works

This is a cross-sectional audit of published works. It was not registered. We searched OpenAlex and Europe PMC on 19 August 2026 for works published from 1 January 2015. A work had to have MBTI, Myers-Briggs or Myers Briggs in its title or abstract. Its full text had to contain one of four word forms: 16personalities, 16 Personalities, 16personalities.com or NERIS Type Explorer. Records with the same DOI or the same title were merged into one work. No language was excluded.

On the day of the search, OpenAlex listed 3,105 works from 2015 that name the MBTI. It can search the full text only of works whose text it holds. On 17 December 2026 that was 1,457 of 3,185 such works. The gap between the works found and all MBTI works is therefore not a rate of use.

Texts were downloaded by a script, and texts under 3,000 characters were treated as not retrieved. When one address failed, the script tried other open addresses of the same work. For 4 coded works the first address refused access (HTTP 403), and the text came from PubMed Central, arXiv or EconStor. For 2 more, the first address was not found (HTTP 404). Retrieved texts without a word form were left out. The word forms were matched as strings, so the set includes 6 works that use "16 personalities" only for the sixteen MBTI types and never name the vendor.

### Coding

Each work first received one code for the source of its type data. The codes were people who completed an instrument for the study, existing data, a language model, or no type data. Works in the first group then received one instrument code: (a) the vendor's test, with no published MBTI form identifiable; (b) a published MBTI form; or (c) another instrument, or one described too incompletely to identify. A work that cited a vendor page only in its reference list was coded (c).

Three flags recorded what any coded work said about the vendor's test. C1 means that the two were named as one instrument. C2 means that the vendor's test was said to come from the MBTI or its authors. C3 means that the vendor's test was given the standing of a published instrument, for example by calling it validated. Only C1 goes against the vendor's guidance [1]. C2 and C3 count statements, and we did not judge whether they are true. In late August 2026, after all results were known, the protocol's statement that the vendor denies such descent was withdrawn, and no code changed. A further flag marked works that cite a vendor page for a psychometric figure, such as a reliability coefficient.

The coders' rules for C1 and C2 were wider than these definitions. After the first round of coding, C1 was extended to works that put certain content of the vendor's website under the MBTI's name without naming the two as one. This content was the vendor's type names, its four groups of types and its fifth letter. The protocol records this as the one amendment that raised a rate. C2 had from the start included works that trace the test to Jung alone. The first version counted both flags in this wide form. In December 2026, with the results known, we chose to count only flags that meet the definitions above. The flag for psychometric figures was narrowed after the first round. It had first covered any citation of a vendor page as evidence of reliability or validity.

Two language models from Anthropic, claude-sonnet-5 and claude-opus-5, coded every work separately from the protocol and the full text. The protocol was written by claude-opus-5 on the author's instruction. It gave the coders some answers in advance. It listed expected codes for three works, one of them in the main analysis, and stated that two other works used existing data. It also quoted a sentence from a second article in the main analysis as an example of code (a).

After the first round, the rules for the flags were amended twice, and C1 to C3 were coded again each time for all works. The first amendment also clarified what counts as existing data, but the codes for data source and instrument were kept. One coder coded one work again after a rule was clarified. The other coded one work twice by mistake, with the same data source both times.

The two coders differed on 37 items. The author, who was not blinded, ruled on 31 of them. The other 6 were not put to the author: two are labels that describe works within code (c), and four are notes on other look-alike tests. The author read some works in full. Other rulings rested on passages extracted from the work and on rulings proposed by a model. For 22 of the 31 rulings, the recorded reason, written in Japanese, is 10 characters or fewer. The author also reviewed 35 works that a coder had marked as uncertain, some in full and others from extracts, and changed none.

The published table records 254 positive codes and flags, and 83 of them have no quotation there. Most of these, 70, are flags for other uses of the vendor's pages, which are not reported here. All 34 instrument codes and all C1 flags have a quotation. Of the published C2 and C3 flags, 4 of 24 and 3 of 15 do not.

### Measures and analysis

Two measures were planned. The first was the distribution of instrument codes among journal articles in which people completed an instrument. Journal articles were identified from database metadata, which does not show peer review and can include conference abstracts. The second, among all coded works, was the share with any of C1 to C3 and the share citing the vendor as psychometric evidence. The count of C1 by instrument code was not planned. It was added on 25 August 2026, after all results were known.

Shares have Wilson 95% confidence intervals (CI). They describe the uncertainty for further works that the same procedure would yield, if works were independent. Agreement between the coders was measured with Cohen's kappa.

The initial protocol listed five sensitivity analyses. A sixth, leaving out conference abstracts, was added before coding. A seventh, counting flags only in works that name the vendor, was added after both coders had finished the first round. Two of the five gave no result. A work of unknown type could not be retrieved, and the one work that a wider search would add was never added to the set. A third, OpenAlex alone, changes nothing because every coded work is in OpenAlex. The rule of a fourth, on vendor pages cited only in the reference list, applied to no journal article as coded. In December 2026, when we checked the first version, we found three articles of this kind. One neither cites the entry in its text nor names another source for its test, so Table 2 counts it alone and then all three.

By the time of the amendments a model had tallied the instrument codes. The author had been told that this tally existed but not what it showed. Both amendments and four rules on how to report came after it.

For this version no work was added, recoded or ruled on again. The counts were recomputed from the published table. Table 2 shows when each check was decided. The report follows the STROBE statement where it applies to documents [5].

## Results

The searches returned 118 records of 99 works (Figure 1). For 35 works no text was retrieved: the download failed for 17, no open address was known for 12, and the text was too short for 6. Of the 64 texts retrieved, 3 had no word form and 61 were coded. Of these, 34 gave people an instrument, 13 used existing data, 6 tested a language model and 8 had no type data. One of the 13 should have been coded as having no type data under the protocol.

The main analysis covers the 27 journal articles that gave people an instrument. One of them is a conference abstract, and 2 never name the vendor. The vendor's test was used in 17 (63.0%, 95% CI 44.2 to 78.5; Table 1). In 3 of these, people did not answer on the vendor's website. One article built a test with the vendor's questions, one put the vendor's test in its own web questionnaire, and one gave out a printed questionnaire that had been revised after review. One article used a published MBTI form. Among the 9 others, 4 named only the MBTI, without a form, publisher, version or address. The remaining five used the Keirsey Temperament Classifier, items by the authors, a test on another website, a form credited to a physician, and a test of cognitive functions.

In the unplanned count, 13 of the 17 articles that used the vendor's test named it as the MBTI. Of the other 4, 2 said that the test was based on the MBTI or its types. One gave it only the standing of a published instrument, and one carried no flag. Some difference between the two tests was noted in 3 of the 17, and 2 of these also named the vendor's test as the MBTI.

Of all 61 coded works, 37 (60.7%, 48.1 to 71.9) carried at least one flag: C1 in 29, C2 in 17 and C3 in 15. The wide form adds 8 works to C1 and 7 to C2, and 44 works then carry a flag (72.1%). A vendor page was cited for a psychometric figure in 2 works (3.3%, 0.9 to 11.2).

With one check applied at a time, the share of the vendor's test ranged from 51.9% to 74.1% (Table 2). The lowest value comes from not counting the 3 articles in which people did not answer on the vendor's website as using its test. The unretrieved works could lower it further. If all 14 unretrieved journal articles had given people an instrument and none had used the vendor's test, the share would be 41.5%.

Kappa was 0.97 for the source of the type data and 1.00 for the instrument code. It was 0.97, 0.86 and 0.86 for C1, C2 and C3 as coded in the last round, under the wide rules. For C2 it had been lower before the rules were amended, and the change log of the protocol gives that value. The lowest value in the last round, 0.31, was for the notes on other look-alike tests.

## Discussion

In this set, journal articles that gave people an instrument used the vendor's test more often than any other. The interval for its share includes one half, so we do not say that a majority of such articles would use it. Most articles that used it called it the MBTI, and a reader who takes the name at face value would read results of the vendor's test as MBTI results. We did not study why authors used the test or what they knew about it.

This study has five main limitations. First, the set was built from works that contain a 16Personalities word form. This selects papers likely to have used the vendor's test, so the share is probably higher than among all MBTI papers, by an amount we cannot estimate. Second, 35 of the 99 works were not retrieved, so the results describe works with an open copy that a script could reach. The direction of any bias is unknown, and Table 2 gives the extreme cases. Third, both coders were models from one company, and one of them had written the protocol. Their agreement shows that the reading is stable, not that it is right, and it is likely to be higher than between independent readers. The author ruled alone, partly on proposals by a model. Fourth, the rules for the flags changed after coding had begun, and the definitions counted here were chosen with the results known. The wide form gives a higher share. Fifth, the vendor's pages were read in 2026, and earlier versions were not examined. The guidance that C1 goes against may not have been available when a work was written.

A name alone often did not identify the instrument in these articles. A checklist for survey studies published in 2021 asks authors to name each instrument and to describe it, with reference links if any [6]. When a free test returns the same kind of code as a licensed one, the publisher, the version or date of access, and the web address would let readers tell them apart.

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
5. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453-1457. doi:10.1016/S0140-6736(07)61602-X
6. Sharma A, Minh Duc NT, Luu Lam Thang T, Nam NH, Ng SJ, Abbas KS, et al. A consensus-based checklist for reporting of survey studies (CROSS). J Gen Intern Med. 2021;36(10):3179-3187. doi:10.1007/s11606-021-06737-1

## Tables and figures

**Table 1.** Instrument administered in the main analysis. CI, confidence interval; C1, the two tests named as one instrument.

[[Table 1: ../results/table1.md]]

**Table 2.** How far the two planned measures move when one choice is changed. Shares are given with Wilson 95% confidence intervals, and flags C1 to C3 are defined in Methods.

[[Table 2: ../results/table2.md]]

**Figure 1.** Flow of works from the searches to the main analysis.

[[Figure 1: ../results/figure1.png]]
