"""Recount the corrected version's numbers from the published data of the first version.

Reads data/*.csv and data/query_log.json (unchanged since the first version), v2/first_round.csv (the flags of the
first round of coding, from commit dff6394 of this repository), v2/audit_lists.tsv (works the December 2026 audit
singled out, with the reason for each), v2/index_check.json (how many of the works that name the MBTI have searchable
full text in OpenAlex) and v2/session_checks.json (counts from session records that are not published). No work was
added, recoded or ruled on again; the main counts use the published codes only.
Writes v2/results/results.json with unrounded values. Standard library only.

Usage (from the repository root): python -I v2/run.py
"""
import csv
import json
import math
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "v2" / "results" / "results.json"
Z95 = 1.959963984540054
MAIN = "journal_article"
CONFERENCE = ("conference", "conference_abstract")
R_FLAGS = ["r%d" % i for i in range(1, 8)]
C_FLAGS = ["c1", "c2", "c3"]
KAPPA_FLAGS = R_FLAGS + ["c0"] + C_FLAGS + ["states_distinction", "third_party_conflation", "text_is_abstract"]
SPLIT_ITEMS = ["instrument_sublabel"] + KAPPA_FLAGS + ["narrow_c1", "narrow_c2", "narrow_c3"]
SHORT_REASON = 10  # characters
# the published quotation column of each kind of code; the other flags have none
QUOTED = {"r4": "quote_r4", "states_distinction": "quote_states_distinction"}


def wilson(k, n):
    """Wilson score 95% interval for k of n."""
    if not 0 <= k <= n or n == 0:
        raise ValueError("%s of %s" % (k, n))
    p, d = k / n, 1 + Z95 ** 2 / n
    mid = (p + Z95 ** 2 / (2 * n)) / d
    half = Z95 * math.sqrt(p * (1 - p) / n + Z95 ** 2 / (4 * n * n)) / d
    return mid - half, mid + half


def share(k, n):
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "p": k / n, "lo": lo, "hi": hi}


def kappa(a, b):
    """Cohen's kappa of two lists of codes; None when only one code is in use."""
    n, ca, cb = len(a), Counter(a), Counter(b)
    observed = sum(x == y for x, y in zip(a, b)) / n
    expected = sum(ca[x] * cb[x] for x in ca) / (n * n)
    return None if expected == 1 else (observed - expected) / (1 - expected)


def read(path, delimiter=","):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def rulings():
    """One ruling per line; the reasons carry unquoted commas, so the csv module would cut them."""
    lines = (ROOT / "data/adjudications.csv").read_text(encoding="utf-8").splitlines()[1:]
    return [line.split(",", 3) for line in lines if line.strip()]


def check_works(rows, log):
    """Each work must appear once, and the coded works must be those whose text was retrieved with a word form."""
    for name, table in (("classification.csv", rows), ("fulltext_log.csv", log)):
        twice = [k for k, n in Counter(r["key"] for r in table).items() if n > 1]
        if twice:
            raise ValueError("%s lists works more than once: %s" % (name, twice[:3]))
    if {r["key"] for r in rows} != {r["key"] for r in log if r["status"] == "ok"}:
        raise ValueError("the coded works are not the works retrieved with a word form")


def audit_lists(rows):
    lists = {}
    for x in read("v2/audit_lists.tsv", "\t"):
        lists.setdefault(x["list"], set()).add(x["key"])
    unknown = set().union(*lists.values()) - {r["key"] for r in rows}
    if unknown:
        raise ValueError("audit_lists.tsv names works that were not coded: %s" % sorted(unknown))
    return lists


def yes(row, column):
    if row[column] not in ("True", "False"):
        raise ValueError("%s of %s is unsettled: %r" % (column, row["key"], row[column]))
    return row[column] == "True"


def instrument(rows, drop=(), to_a=(), not_a=(), venues=(MAIN,)):
    """The share of the vendor's test among works that administered an instrument to people."""
    m = [r for r in rows if r["work_venue_class"] in venues and r["e_final"] == "E1" and r["key"] not in drop]
    return share(sum((r["instrument_final"] == "a" or r["key"] in to_a) and r["key"] not in not_a for r in m), len(m))


def any_flag(rows, drop=(), not_c1=(), not_c2=(), prefix=""):
    """The share of coded works with at least one of C1-C3."""
    m = [r for r in rows if r["key"] not in drop]
    k = sum((yes(r, prefix + "c1_final") and r["key"] not in not_c1) or (yes(r, prefix + "c2_final") and r["key"] not in not_c2)
            or yes(r, prefix + "c3_final") for r in m)
    return share(k, len(m))


def first_round(rows):
    """Flags of the first round, before the rules were amended: works flagged by both coders or by either, and kappa."""
    old = read("v2/first_round.csv")
    if sorted(r["key"] for r in old) != sorted(r["key"] for r in rows):
        raise ValueError("first_round.csv and classification.csv list different works")
    one, two = ([any(yes(r, f + c) for f in C_FLAGS) for r in old] for c in ("_c1", "_c2"))
    r4 = [(yes(r, "r4_c1"), yes(r, "r4_c2")) for r in old]
    return {"psychometrics": {"both": sum(all(x) for x in r4), "either": sum(any(x) for x in r4)},
            "both": share(sum(a and b for a, b in zip(one, two)), len(old)),
            "either": share(sum(a or b for a, b in zip(one, two)), len(old)),
            "kappa": {f: kappa([r[f + "_c1"] for r in old], [r[f + "_c2"] for r in old]) for f in C_FLAGS}}


def flow(log):
    q = json.loads((ROOT / "data/query_log.json").read_text(encoding="utf-8"))
    status, ja = Counter(r["status"] for r in log), Counter(r["status"] for r in log if r["work_venue_class"] == MAIN)
    lost = ("fetch_failed", "no_url", "too_short")
    return {"openalex_frame": q["denominators"]["openalex_from_2015"], "europepmc_frame": q["denominators"]["europepmc_from_2015"],
            "records": q["rows"], "works": len(log), "not_retrieved": sum(status[s] for s in lost),
            **{s: status[s] for s in lost}, "retrieved": status["ok"] + status["no_word_form"],
            "no_word_form": status["no_word_form"], "coded": status["ok"],
            "journal_articles": sum(ja.values()), "journal_not_retrieved": sum(ja[s] for s in lost),
            "journal_no_word_form": ja["no_word_form"], "journal_coded": ja["ok"], "other_venues": len(log) - sum(ja.values()),
            "other_venues_coded": status["ok"] - ja["ok"]}


def refused_then_found(log):
    """Coded works whose first address answered 403 or 404 and whose text came from another address."""
    ok = [r for r in log if r["status"] == "ok"]
    return ({r["key"] for r in ok if "http_403" in r["note"]}, {r["key"] for r in ok if "http_404" in r["note"]})


def main_table(rows, lists):
    m = [r for r in rows if r["work_venue_class"] == MAIN and r["e_final"] == "E1"]
    out, years = {}, year_of()
    for code in "abc":
        w = [r for r in m if r["instrument_final"] == code]
        out[code] = {**share(len(w), len(m)), **{f: sum(yes(r, f + "_final") for r in w) for f in C_FLAGS}}
    out["c_sublabels"] = dict(Counter(r["instrument_sublabel"] or "none" for r in m if r["instrument_final"] == "c"))
    out["unnamed_vendor_in_references"] = sum(r["instrument_sublabel"] == "c-unnamed" and r["key"] in lists["unnamed_lists_vendor_page"] for r in m)
    out["a_named_mbti"] = share(out["a"]["c1"], out["a"]["k"])
    in_a = [r for r in m if r["instrument_final"] == "a"]
    old = {r["key"]: (yes(r, "c1_c1"), yes(r, "c1_c2")) for r in read("v2/first_round.csv")}
    out["a_first_round_c1"] = {"both": sum(all(old[r["key"]]) for r in in_a), "either": sum(any(old[r["key"]]) for r in in_a)}
    out["a_content_only_c1"] = sum(r["key"] in lists["content_only_c1"] for r in in_a)
    rest = [r for r in in_a if not yes(r, "c1_final")]
    out["a_not_c1"] = {"n": len(rest), "c2": sum(yes(r, "c2_final") for r in rest),
                       "c3_only": sum(yes(r, "c3_final") and not yes(r, "c2_final") for r in rest),
                       "none": sum(yes(r, "c0_final") for r in rest)}
    noted = [r for r in in_a if yes(r, "states_distinction_final")]
    out["a_difference_noted"] = {"n": len(noted), "also_c1": sum(yes(r, "c1_final") for r in noted)}
    when = [years[r["key"]] for r in m]
    out.update(first_year=min(when), last_year=max(when), since_2022=sum(y >= 2022 for y in when),
               abstracts=sum(yes(r, "text_is_abstract") for r in m),
               vendor_not_named=sum(r["key"] in lists["vendor_not_named"] for r in m))
    return out


def year_of():
    """Publication year by work key, from corpus.csv (keyed as in the first version's fetch_fulltext.work_key)."""
    out = {}
    for r in read("data/corpus.csv"):
        out[re.sub(r"[^a-z0-9]+", "_", (r["doi"] or r["source_id"]).lower()).strip("_")[:100]] = int(r["year"])
    return out


def all_works(rows, lists):
    return {"gate": dict(Counter(r["e_final"] for r in rows)),
            "instrument": dict(Counter(r["instrument_final"] for r in rows if r["e_final"] == "E1")),
            "any_flag": any_flag(rows), "flags": {f: sum(yes(r, f + "_final") for r in rows) for f in R_FLAGS + C_FLAGS},
            "psychometrics_first_round": first_round(rows)["psychometrics"],
            "abstract_only": sum(yes(r, "text_is_abstract") for r in rows),
            "psychometrics": share(sum(yes(r, "r4_final") for r in rows), len(rows)),
            "c2_from_jung_only": len(lists["jung_only_c2"])}


def checks(rows, log, lists):
    """Every check of how far the two planned measures move; report.py says when each was decided."""
    r403, r404 = refused_then_found(log)
    abstracts = {r["key"] for r in rows if yes(r, "text_is_abstract")}
    chapter = {r["key"] for r in rows if r["key"] in lists["same_study"] and r["work_venue_class"] == "book_chapter"}
    missing = flow(log)["journal_not_retrieved"]
    before = first_round(rows)
    a, n = instrument(rows)["k"], instrument(rows)["n"]
    return {
        "conference_added": {"m1": instrument(rows, venues=(MAIN,) + CONFERENCE)},
        "reference_only_low": {"m1": instrument(rows, to_a=lists["reference_list_only"] - lists["reference_list_also_cited"])},
        "reference_only_high": {"m1": instrument(rows, to_a=lists["reference_list_only"])},
        "abstracts_out": {"m1": instrument(rows, abstracts), "m2": any_flag(rows, abstracts)},
        "narrow_flags": {"m2": any_flag(rows, prefix="narrow_")},
        "first_round_both": {"m2": before["both"]},
        "first_round_either": {"m2": before["either"]},
        "content_only_out": {"m2": any_flag(rows, not_c1=lists["content_only_c1"], not_c2=lists["content_only_c2"])},
        "vendor_not_named_out": {"m1": instrument(rows, lists["vendor_not_named"]), "m2": any_flag(rows, lists["vendor_not_named"])},
        "refused_403_out": {"m1": instrument(rows, r403), "m2": any_flag(rows, r403)},
        "refused_any_out": {"m1": instrument(rows, r403 | r404), "m2": any_flag(rows, r403 | r404)},
        "supplied_out": {"m1": instrument(rows, lists["answer_supplied"]), "m2": any_flag(rows, lists["flag_answer_supplied"])},
        "off_site_not_a": {"m1": instrument(rows, not_a=lists["off_vendor_site"])},
        "same_study_once": {"m2": any_flag(rows, chapter)},
        "unretrieved_none_a": {"m1": share(a, n + missing)},
        "unretrieved_all_a": {"m1": share(a + missing, n + missing)},
    }


def single_range(found):
    """Lowest and highest share of the vendor's test when one check is applied at a time (unretrieved works aside)."""
    ps = [c["m1"]["p"] for name, c in found.items() if "m1" in c and not name.startswith("unretrieved")]
    return {"low": min(ps), "high": max(ps)}


def conduct(rows, log):
    """Counts behind the statements on how the study was done."""
    ruled = rulings()
    done = {(k, item) for k, item, _, _ in ruled}
    pairs = [(r["key"], i, r["c1_" + i] if i in ("e", "instrument", "instrument_sublabel") else r[i + "_c1"],
              r["c2_" + i] if i in ("e", "instrument", "instrument_sublabel") else r[i + "_c2"])
             for r in rows for i in ["e", "instrument"] + SPLIT_ITEMS]
    split = [(k, i) for k, i, a, b in pairs if a != b]
    both = [r for r in rows if r["c1_e"] == r["c2_e"] == "E1"]
    third = [(r["third_party_conflation_c1"], r["third_party_conflation_c2"]) for r in rows]
    ks = {f: kappa([r[f + "_c1"] for r in rows], [r[f + "_c2"] for r in rows]) for f in KAPPA_FLAGS}
    ks["gate"] = kappa([r["c1_e"] for r in rows], [r["c2_e"] for r in rows])
    ks["instrument"] = kappa([r["c1_instrument"] for r in both], [r["c2_instrument"] for r in both])
    r403, r404 = refused_then_found(log)
    unsure = {r["key"] for r in rows if r["uncertain_by"]}
    return {"split_items": len(split), "ruled": len(ruled), "split_not_ruled": len(set(split) - done),
            "ruled_narrow": sum(item.startswith("narrow_") for _, item in done),
            "uncertain": len(unsure), "uncertain_ruled": len(unsure & {k for k, _ in done}),
            "short_reasons": sum(len(x[3].strip()) <= SHORT_REASON for x in ruled),
            "read_unchanged": len(read("data/discharged.csv")), "codes": quotations(rows, done),
            "refused_403": len(r403), "refused_404": len(r404), "kappa": ks, "kappa_first_round": first_round(rows)["kappa"], "kappa_instrument_n": len(both),
            "third_party": {"either": sum("True" in t for t in third), "both": sum(t == ("True", "True") for t in third)}}


def quotations(rows, ruled):
    """Positive codes by kind, and how many have a quotation in the published table. A C2 or C3 set by the author's
    ruling has none: the quotation column holds the first coder's quotations, and that coder had not set the flag."""
    kinds = {}

    def add(kind, quoted):
        got = kinds.setdefault(kind, {"set": 0, "quoted": 0})
        got["set"] += 1
        got["quoted"] += bool(quoted)

    for r in rows:
        add("source", r["quote_e"])
        if r["e_final"] == "E1":
            add("instrument", r["quote_instrument"])
        for f in R_FLAGS + ["states_distinction"]:
            if yes(r, f + "_final"):
                add(f if f in QUOTED else "other_vendor_uses", f in QUOTED and r[QUOTED[f]])
        for f in C_FLAGS:
            if yes(r, f + "_final"):
                add(f, r["quote_conflation"] and (r["key"], f) not in ruled)
        if yes(r, "text_is_abstract"):
            add("abstract", False)
    total, quoted = sum(k["set"] for k in kinds.values()), sum(k["quoted"] for k in kinds.values())
    return {"set": total, "quoted": quoted, "not_quoted": total - quoted,
            "kinds": {k: {**v, "not_quoted": v["set"] - v["quoted"]} for k, v in kinds.items()}}


def build():
    rows, log = read("data/classification.csv"), read("data/fulltext_log.csv")
    check_works(rows, log)
    lists = audit_lists(rows)
    found = checks(rows, log, lists)
    return {"flow": flow(log), "main": main_table(rows, lists), "all": all_works(rows, lists), "checks": found,
            "single_range": single_range(found),
            "index": json.loads((ROOT / "v2/index_check.json").read_text(encoding="utf-8")),
            "sessions": json.loads((ROOT / "v2/session_checks.json").read_text(encoding="utf-8")),
            "conduct": conduct(rows, log),
            "audit_lists": {k: len(v) for k, v in lists.items()}}


if __name__ == "__main__":
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(build(), indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print("wrote", OUT.relative_to(ROOT))
