"""Automated checks on the site's data and content. Run: python tools/test_knowledge.py (exits non-zero on failure).

Checks field positions, sample records, batching scenarios, content directives, and the public-sources-only policy.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from achlib import LAYOUTS, check_digit, validate, ROOT

fail = []
def ok(cond, msg):
    if not cond: fail.append(msg)
J = lambda n: json.load(open(os.path.join(ROOT, "data", n + ".json")))

# 1. Field positions and lengths; every field publicly sourced
for rid, r in LAYOUTS.items():
    pos = 1
    for f in r["fields"]:
        ok(f["start"] == pos, f"{f['id']}: starts {f['start']}, expected {pos}")
        ok(f["end"] - f["start"] + 1 == f["length"], f"{f['id']}: length mismatch")
        ok(f.get("authority") == "PUB", f"{f['id']}: authority {f.get('authority')} (public sources only)")
        pos = f["end"] + 1
    ok(pos == 95, f"{rid}: ends at {pos-1}, not 94")
ids = [f["id"] for r in LAYOUTS.values() for f in r["fields"]]
ok(len(ids) == len(set(ids)), "duplicate field IDs")

# 2. Public-sources-only policy across data and content
for fn in os.listdir(os.path.join(ROOT, "data")):
    txt = open(os.path.join(ROOT, "data", fn)).read()
    ok('"RULES"' not in txt, f"data/{fn}: contains RULES-sourced items")
cdir = os.path.join(ROOT, "content")
for fn in os.listdir(cdir):
    txt = open(os.path.join(cdir, fn)).read()
    if fn != "about.md":
        ok("{RULES}" not in txt, f"content/{fn}: contains a RULES tag")
    for k in re.findall(r"\{\{fields:([A-Z0-9_]+)\}\}", txt):
        ok(k in LAYOUTS, f"content/{fn}: unknown layout {k}")

# 2b. Coverage: return/NOC addenda present; all 23 SEC codes; field detail only for PPD, CCD, WEB, CIE
ok({"AD99", "AD98"} <= set(LAYOUTS), "return/NOC addenda layouts missing")
sec = J("sec_codes")["codes"]
ok(len(sec) == 23 and len({c["code"] for c in sec}) == 23, f"expected 23 SEC codes, found {len(sec)}")
ok({c["code"] for c in sec if c["coverage"] == "Detailed"} == {"PPD", "CCD", "WEB", "CIE"}, "detailed SEC codes must be exactly PPD, CCD, WEB, CIE")

tc = J("transaction_codes")["codes"]
codes = [c["code"] for c in tc]
ok(len(codes) == len(set(codes)) and {"21", "26", "31", "36", "41", "46", "51", "55", "56"} <= set(codes), "transaction code list incomplete")
ok(all(c["authority"] in ("PUB", "GOV") for c in tc), "transaction codes must be PUB or GOV")

# 3. Samples: 94 characters; the full file validates cleanly
smp = J("samples")["samples"]
for fn in os.listdir(cdir):
    for k in re.findall(r"\{\{sample:([a-z0-9_]+)\}\}", open(os.path.join(cdir, fn)).read()):
        ok(k in smp, f"content/{fn}: unknown sample {k}")
n_rec = 0
for k, s in smp.items():
    for l in s["lines"]:
        n_rec += 1
        ok(len(l) == 94, f"sample {k}: line of length {len(l)}")
ok(not validate(smp["full_file"]["lines"]), "sample full_file does not validate")

# 4. Scenarios: 1–6 reconcile, 7–10 flagged
scn = J("scenarios")["scenarios"]
ok(len(scn) == 10, f"expected 10 scenarios, found {len(scn)}")
for s in scn:
    ok(all(len(l) == 94 for l in s["lines"]), f"scenario {s['n']}: bad line length")
    ok(bool(validate(s["lines"])) == (s["n"] >= 7), f"scenario {s['n']}: unexpected validation result")

# 5. Arithmetic
ok(check_digit("12345678") == 0 and check_digit("09100001") == 9, "check digit function")

print(f"{len(ids)} fields, {n_rec} sample records, {len(scn)} scenarios checked")
if fail:
    print("FAILURES:\n- " + "\n- ".join(fail)); sys.exit(1)
print("All checks passed.")
