"""Tests of v2/run.py. Usage (from the repository root): python -I v2/tests/test_core.py"""
import json
import sys
from pathlib import Path

V2 = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(V2))
import run  # noqa: E402


def close(a, b, tol=5e-5):
    return abs(a - b) <= tol


def test_wilson_matches_published_bounds():
    lo, hi = run.wilson(17, 27)
    assert close(lo, 0.4423, 1e-3) and close(hi, 0.7847, 1e-3), (lo, hi)
    assert run.wilson(0, 10)[0] == 0 or close(run.wilson(0, 10)[0], 0)


def test_kappa_of_known_tables():
    assert run.kappa(list("aabb"), list("aabb")) == 1
    assert close(run.kappa(list("aabb"), list("abab")), 0)
    assert run.kappa(list("aaaa"), list("aaaa")) is None


def test_main_figures_equal_the_first_version():
    first, now = json.loads((run.ROOT / "data/results.json").read_text(encoding="utf-8")), run.build()
    a = first["m1"]["distribution"]["a"]
    assert (a["k"], a["n"]) == (now["main"]["a"]["k"], now["main"]["a"]["n"]) and close(a["ci_low"], now["main"]["a"]["lo"])
    flag = first["m2"]["any_conflation"]
    assert (flag["k"], flag["n"]) == (now["all"]["any_flag"]["k"], now["all"]["any_flag"]["n"])
    for arm, key in (("S1", "conference_added"), ("S6", "abstracts_out")):
        b = first["sensitivity"][arm]["m1"]["distribution"]["a"]
        assert (b["k"], b["n"]) == (now["checks"][key]["m1"]["k"], now["checks"][key]["m1"]["n"]), arm


def test_listed_flags_were_set_in_the_published_table():
    rows = run.read("data/classification.csv")
    lists, by = run.audit_lists(rows), {r["key"]: r for r in rows}
    for name, flag in (("content_only_c1", "c1"), ("content_only_c2", "c2"), ("jung_only_c2", "c2")):
        assert lists[name] and all(run.yes(by[k], flag + "_final") for k in lists[name]), name
    unnamed = lists["unnamed_lists_vendor_page"]
    assert unnamed and all(by[k]["instrument_sublabel"] == "c-unnamed" for k in unnamed)


def test_first_round_agreement_equals_the_value_in_the_change_log():
    got = run.first_round(run.read("data/classification.csv"))
    log = (run.ROOT / "data/coding_protocol.md").read_text(encoding="utf-8")
    assert "C2 at %.2f is" % got["kappa"]["c2"] in log, got["kappa"]
    assert got["both"]["k"] <= got["either"]["k"]
    assert 0 < got["psychometrics"]["both"] <= got["psychometrics"]["either"]


def test_agreement_equals_the_first_version_apart_from_rounding():
    ks = run.build()["conduct"]["kappa"]
    published = {r["code"]: r["kappa"] for r in run.read("data/agreement.csv")}
    for code, key in (("E gate", "gate"), ("C1", "c1"), ("C2", "c2"), ("C3", "c3"), ("R4", "r4")):
        assert close(float(published[code]), ks[key]), code


def test_an_unsettled_flag_stops_the_count():
    rows = run.read("data/classification.csv")
    rows[0]["c1_final"] = ""
    try:
        run.any_flag(rows)
    except ValueError:
        return
    raise AssertionError("a blank flag was counted")


def test_a_work_listed_twice_stops_the_count():
    rows, log = run.read("data/classification.csv"), run.read("data/fulltext_log.csv")
    run.check_works(rows, log)
    for broken in ((rows + rows[:1], log), (rows, log + log[:1]), (rows[1:], log)):
        try:
            run.check_works(*broken)
        except ValueError:
            continue
        raise AssertionError("a broken list of works was counted")


def test_a_changed_code_changes_the_count():
    rows = run.read("data/classification.csv")
    before = run.instrument(rows)["k"]
    hit = next(r for r in rows if r["instrument_final"] == "a" and r["work_venue_class"] == run.MAIN)
    hit["instrument_final"] = "c"
    assert run.instrument(rows)["k"] == before - 1


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    for name, f in tests:
        f()
        print("ok", name)
    print("%d tests passed" % len(tests))
