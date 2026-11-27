"""Automated checks on the shared knowledge. Run: python tools/test_knowledge.py (exits non-zero on failure)."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from achlib import LAYOUTS, check_digit, validate, ROOT

fail = []
def ok(cond, msg):
    if not cond: fail.append(msg)

# 1. Field positions and lengths
for rid, r in LAYOUTS.items():
    pos = 1
    for f in r["fields"]:
        ok(f["start"] == pos, f"{f['id']}: starts {f['start']}, expected {pos}")
        ok(f["end"] - f["start"] + 1 == f["length"], f"{f['id']}: length mismatch")
        ok(f.get("authority") in ("PUB", "RULES", "FED", "REC", "ILL", "UNV"), f"{f['id']}: missing authority")
        pos = f["end"] + 1
    ok(pos == 95, f"{rid}: ends at {pos-1}, not 94")
ids = [f["id"] for r in LAYOUTS.values() for f in r["fields"]]
ok(len(ids) == len(set(ids)), "duplicate field IDs")

# 2. SEC applicability references real layouts
sec = json.load(open(os.path.join(ROOT, "data", "sec_codes.json")))["codes"]
for c in sec:
    lay = c["entry_layout"].split(" ")[0]
    if lay.startswith("ED_"):
        ok(lay in LAYOUTS, f"SEC {c['code']}: unknown layout {lay}")

# 3. Every sample record in the knowledge files is 94 characters; full files validate as expected
kdir = os.path.join(ROOT, "knowledge")
n_rec = 0
for name in sorted(os.listdir(kdir)):
    text = open(os.path.join(kdir, name)).read()
    for block in re.findall(r"```\n(.*?)```", text, re.S):
        recs = [l for l in block.split("\n") if re.match(r"^[156789]\d", l) and len(l) >= 80 and not re.search(r"[…←·]", l)]
        for l in recs:
            n_rec += 1
            ok(len(l) == 94, f"{name}: record of length {len(l)}: {l[:30]}…")
        if name.startswith("05") and recs and recs[0][0] == "1":
            ok(len(recs) % 10 == 0, f"{name}: scenario file not blocked")

# 4. Scenario validation matches expectations (1–6 clean, 7–10 flagged)
text = open(os.path.join(kdir, "05_batching_scenarios.md")).read()
files = [b.strip("\n").split("\n") for b in re.findall(r"```\n(.*?)```", text, re.S)]
ok(len(files) == 10, f"expected 10 scenario files, found {len(files)}")
for i, f in enumerate(files, 1):
    findings = validate(f)
    ok(bool(findings) == (i >= 7), f"scenario {i}: unexpected findings {findings}")

# 5. Check digit and hash arithmetic
ok(check_digit("12345678") == 0 and check_digit("09100001") == 9, "check digit function")
ok(str(9100001 + 9100001 + 2100002).zfill(10) == "0020300004", "hash example")

print(f"{len(ids)} fields, {len(sec)} SEC codes, {n_rec} sample records, {len(files)} scenario files checked")
if fail:
    print("FAILURES:\n- " + "\n- ".join(fail)); sys.exit(1)
print("All knowledge checks passed.")
