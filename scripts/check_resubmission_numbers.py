"""Check the typed tables and headline numbers of the Food Security resubmission
against the saved artefacts. Exits non-zero on any mismatch.
    python scripts/check_resubmission_numbers.py   (from the repository root)
"""
import csv, json, re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]; D = R / "data/derived"; M = R / "docs/resubmission-food-security"
rd = lambda f: list(csv.DictReader(open(D / f, encoding="utf8")))
js = lambda f: json.load(open(D / f, encoding="utf8"))
txt = {f: re.sub(r"\s+", " ", (M / f"{f}.tex").read_text(encoding="utf8")) for f in ("main", "introduction", "methods", "results", "discussion", "supplementary")}
bad = n = 0
def need(doc, s):
    global bad, n; n += 1
    if s not in txt[doc]: bad += 1; print("MISSING in", doc, ":", s)
import decimal
def p(x, k=1): return str((decimal.Decimal(str(x)) * 100).quantize(decimal.Decimal(1).scaleb(-k), decimal.ROUND_HALF_UP))
def f(x, k=0): return str(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-k), decimal.ROUND_HALF_UP))
name = {"all": "All households", "rural": "Rural", "urban": "Urban", "1 poorest fifth": "Poorest fifth", "2 second": "Second fifth", "3 middle": "Middle fifth",
        "4 fourth": "Fourth fifth", "5 richest fifth": "Richest fifth", "1 primary or none": "Primary or none", "2 secondary": "Secondary", "3 higher": "Higher",
        "female head": "Female", "male head": "Male", "1-3": "1--3 people", "4-6": "4--6 people", "7 or more": "7 or more people", "improved water": "Improved water",
        "unimproved water": "Other water", "improved sanitation": "Improved, unshared sanitation", "unimproved or shared": "Other sanitation"}
for r in rd("fs_profile_households.csv"):
    need("results", f"{name.get(r['group'], r['group'])} & {int(r['n']):,} & {p(r['prev'])} ({p(r['lo'])}--{p(r['hi'])}) & {p(r['share_of_severe'])} \\\\")
for r in rd("fs_profile_zone.csv"):
    need("results", f"{r['group']} & {r['n_lga']} & {r['n_unsampled']} & {f(r['E_count'])} ({f(r['lo'])}--{f(r['hi'])}) & {p(r['pop_share_above'])} ({p(r['pop_lo'])}--{p(r['pop_hi'])}) \\\\")
t, q = js("fs_targeting.json"), js("fs_profile.json")
rng = lambda v: f"({f(v['lo'])}--{f(v['hi'])})" if isinstance(v, dict) else f"({f(v[1])}--{f(v[2])})"
g = lambda v, k: v[k] if isinstance(v, dict) else v[{"mean": 0, "lo": 1, "hi": 2}[k]]
need("results", f"Nigeria & 774 & 120 & {f(g(t['count_all'],'mean'))} {rng(t['count_all'])} & {p(g(t['people_share'],'mean'))} ({p(g(t['people_share'],'lo'))}--{p(g(t['people_share'],'hi'))})")
need("results", f"about {f(g(t['crisis_in_selected'],'mean'))} high-burden LGAs {rng(t['crisis_in_selected'])}")
need("results", f"about {f(g(t['crisis_missed'],'mean'))} {rng(t['crisis_missed'])}")
need("results", f"{p(g(t['undercoverage'],'mean'),0)}\\% of all high-burden LGAs ({p(g(t['undercoverage'],'lo'),0)}--{p(g(t['undercoverage'],'hi'),0)}\\%)")
need("results", f"about {f(g(t['people_missed_millions'],'mean'))} million people ({f(g(t['people_missed_millions'],'lo'))}--{f(g(t['people_missed_millions'],'hi'))} million)")
need("results", f"{p(g(t['leakage'],'mean'),0)}\\% of the LGAs selected ({p(g(t['leakage'],'lo'),0)}--{p(g(t['leakage'],'hi'),0)}\\%)")
need("results", f"about {f(g(t['people_millions'],'mean'))} million people ({f(g(t['people_millions'],'lo'))}--{f(g(t['people_millions'],'hi'))} million)")
need("results", f"{t['n_unsurveyed_north']} of them are in the North East"); need("results", f"about {f(t['unsurveyed_expected'])} of the 120")
c = q["count_north_east_west"]; need("results", f"{f(c['mean'])} of them ({f(c['ci'][0])}--{f(c['ci'][1])}), or {p(c['share_of_total'],0)}\\%")
for z, v in t["whole_zone_holdout"].items():
    need("supplementary", f"{z} & {v['n']} & {p(v['mean_predicted'])} & {p(v['mean_observed'])} & {p(v['coverage'])} \\\\")
st = {r["group"]: r for r in rd("fs_profile_state.csv")}
need("results", f"about {f(g(t['crisis_missed'],'mean') + float(st['NG-KN']['E_count']) + float(st['NG-GO']['E_count']))} high-burden LGAs would have been missed")
for k, lab in (("wealth_z", "0.38"), ("urban", "1.58"), ("head_male", "0.90"), ("improved_sanitation", "0.91")):
    r = next(x for x in rd("household_coefficients.csv") if x["term"] == k); assert f(r["OR"], 2) == lab, (k, r["OR"])
    need("results", f"{f(r['OR_lo'],2)}--{f(r['OR_hi'],2)}")
es = rd("lga_estimates.csv"); P = [float(x["P_exceed_050"]) for x in es]
assert sum(v > .95 for v in P) == 32 and sum(v < .05 for v in P) == 509 and 774 - 32 - 509 == 233
for fn, cov, sd in (("calibration_lga_cv", "94.0", "1.11"), ("calibration_exact", "89.0*", "1.18*"), ("calibration_matched", "90.0", "1.18*"), ("calibration_summary", "77.5*", "1.65*")):
    pr = js(fn + ".json")["primary"]; assert p(pr["coverage_abs_z_le_1_96"]) == cov.strip("*") and f(pr["sd_z"], 2) == sd.strip("*"), (fn, pr)
    need("results", f"& {cov} & "); need("results", f"{sd} \\\\")
print(f"{n} strings checked, {bad} missing"); sys.exit(bool(bad))
