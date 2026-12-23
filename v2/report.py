"""Make the two tables and the figure from v2/results/results.json. Numbers are rounded here, once.

Usage (from the repository root): python -I v2/report.py
"""
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

RESULTS = Path(__file__).resolve().parent / "results"
INK, MUTED, RULE = "#222222", "#555555", "#8a8a8a"


def cell(s, missing="not affected"):
    if s is None:
        return missing
    return "%d/%d, %.1f%% (%.1f-%.1f)" % (s["k"], s["n"], 100 * s["p"], 100 * s["lo"], 100 * s["hi"])


def table(header, rows):
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    return "\n".join(lines + ["| " + " | ".join(str(v) for v in r) + " |" for r in rows]) + "\n"


def table1(r):
    m = r["main"]
    names = (("a", "The vendor's test"), ("b", "A published MBTI form"),
             ("c", "Another instrument, or one not identifiable"))
    rows = [[label, "%d" % m[c]["k"], "%.1f%% (%.1f-%.1f)" % tuple(100 * m[c][x] for x in ("p", "lo", "hi"))]
            for c, label in names]
    return table(["Instrument administered", "Articles", "Share (95% CI)"], rows)


def table2(r):
    c, audit, august = r["checks"], "December 2026, results known", "August 2026, results known"
    labels = (
        ("conference_added", "Conference papers added", "Planned"),
        ("reference_only_low", "Vendor only in the reference list counted as its test: one article", audit),
        ("reference_only_high", "The same: all three articles", audit),
        ("abstracts_out", "Works whose retrieved text is only an abstract left out", "Before coding"),
        ("narrow_flags", "Flags only where the work names the vendor", "After coding began"),
        ("first_round_both", "Works flagged in the first round, before the rules changed: by both coders", audit),
        ("first_round_either", "The same: by at least one coder", audit),
        ("content_only_out", "Flags that rest only on the vendor's content not counted", audit),
        ("vendor_not_named_out", "Works that never name the vendor left out", audit),
        ("refused_403_out", "Works fetched elsewhere after a refusal (HTTP 403) left out", audit),
        ("supplied_out", "Works whose answer the coders were given before coding left out", audit),
        ("off_site_not_a", "Vendor's test given outside its website not counted", audit),
        ("same_study_once", "One study published twice counted once", audit),
        ("unretrieved_none_a", "All unretrieved journal articles gave people an instrument, none the vendor's test", august),
        ("unretrieved_all_a", "The same, all the vendor's test", august),
    )
    labels = [(key, label, when.replace(" 2026", "\u00a02026")) for key, label, when in labels]  # month and year stay together
    rows = [["Main analysis", "Planned; flag rules changed after coding began", cell(r["main"]["a"]), cell(r["all"]["any_flag"])]]
    rows += [[label, when, cell(c[key].get("m1")),
              cell(c[key].get("m2"), "not computed" if key.startswith("unretrieved") else "not affected")] for key, label, when in labels]
    return table(["Analysis", "When decided", "Vendor's test among journal articles", "Any of flags C1-C3 among coded works"], rows)


def table3():
    return table(["Work", "Answers given", "In the main analysis"], [
        ["Article [3]", "People completed an instrument; code (a); flag for psychometric figures", "Yes"],
        ["Conference abstract, doi:10.1016/j.jand.2025.06.390", "Code (a); calls the test the MBTI; is a conference abstract", "Yes"],
        ["Conference abstract, doi:10.4992/pacjpa.89.0_423", "C1 and C2; is a conference abstract", "No"],
        ["Review, doi:10.3389/fncom.2026.1800284", "No type data; C1 and C3", "No"],
        ["Two other works", "Used existing data", "No"],
    ])


def figure1(r, path):
    f, m = r["flow"], r["main"]
    steps = [
        ("Works found by the two searches", f["works"], "not retrieved: %d (failed %d, no address %d, too short %d)" % (
            f["not_retrieved"], f["fetch_failed"], f["no_url"], f["too_short"])),
        ("Full text retrieved", f["retrieved"], "no 16Personalities word form: %d" % f["no_word_form"]),
        ("Coded", f["coded"], "not journal articles: %d" % f["other_venues_coded"]),
        ("Coded journal articles", f["journal_coded"], "no instrument given to people: %d" % (f["journal_coded"] - m["a"]["n"])),
        ("Main analysis", m["a"]["n"], ""),
    ]
    fig, ax = plt.subplots(figsize=(6.0, 3.6), dpi=200)
    ax.set_xlim(0, 10)
    ax.set_ylim(-0.5, len(steps) - 0.4)
    ax.axis("off")
    for i, (label, n, lost) in enumerate(steps):
        y = len(steps) - 1 - i
        ax.text(2.3, y, "%s\nn = %d" % (label, n), ha="center", va="center", fontsize=8.5, color=INK,
                bbox={"boxstyle": "round,pad=0.35", "fc": "white", "ec": RULE, "lw": 1})
        if lost:
            ax.annotate("", (2.3, y - 0.7), (2.3, y - 0.3), arrowprops={"arrowstyle": "->", "color": RULE})
            ax.text(4.6, y - 0.5, lost, ha="left", va="center", fontsize=8, color=MUTED)
            ax.plot([2.3, 4.5], [y - 0.5, y - 0.5], color=RULE, lw=0.8)
    fig.savefig(path, bbox_inches="tight", metadata={"Software": None})
    plt.close(fig)


if __name__ == "__main__":
    data = json.loads((RESULTS / "results.json").read_text(encoding="utf-8"))
    (RESULTS / "table1.md").write_text(table1(data), encoding="utf-8")
    (RESULTS / "table2.md").write_text(table2(data), encoding="utf-8")
    (RESULTS / "table3.md").write_text(table3(), encoding="utf-8")
    figure1(data, RESULTS / "figure1.png")
    print("wrote table1.md, table2.md, table3.md and figure1.png")
