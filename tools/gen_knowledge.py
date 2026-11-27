"""Generates the data-driven knowledge files (02, 03, 04, 06) from data/*.json."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = lambda n: json.load(open(os.path.join(ROOT, "data", n + ".json")))
K = os.path.join(ROOT, "knowledge")
os.makedirs(K, exist_ok=True)
DISC = ("> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, "
        "including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with "
        "Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts "
        "no responsibility for use of this material.")
AUTH = "Authority codes: PUB = official public Nacha guidance · RULES = licensed Nacha Operating Rules, needs authorized verification · FED = Federal Reserve public material · REC = engineering recommendation · ILL = illustrative · UNV = unverified."
esc = lambda s: str(s).replace("|", "\\|")


def write(name, lines):
    open(os.path.join(K, name), "w").write("\n".join(lines) + "\n")


# 02 record layouts
L = D("record_layouts")
o = ["# 02 — Record layouts and field definitions", "", DISC, "", AUTH, "",
     "Generated from `data/record_layouts.json` (stable field IDs like `BH-07`). Positions are 1-based and inclusive; every record is 94 characters.", ""]
for r in L["records"]:
    o += [f"## {r['id']} — {r['title']}", "",
          f"Record type code `{r['record_type_code']}` · applies to: {', '.join(r['applies_to'])} · authority: {r['authority']} · sources: {', '.join(r['source_ids'])}", "",
          "| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for f in r["fields"]:
        vals = "; ".join(f.get("permitted_values", []) or []) or (f.get("format") or "")
        if f.get("permitted_values") and f.get("format"):
            vals += "; " + f["format"]
        o.append(f"| {f['id']} | {f['positions']} | {f['length']} | {esc(f['name'])} | {f['data_type']} | {f['requirement']} | {esc(f['description'])} | {esc(vals)} | {('`'+esc(f['example'])+'`') if f.get('example') else ''} |")
    deps = [(f["id"], d) for f in r["fields"] for d in f.get("dependencies", [])]
    if deps:
        o += ["", "**Dependencies:**", ""] + [f"- {i}: {esc(d)}" for i, d in deps]
    notes = [(f["id"], f["authority_note"]) for f in r["fields"] if f.get("authority_note")]
    o += [f"- {i}: {n}" for i, n in notes]
    o.append("")
write("02_record_layouts.md", o)

# 03 SEC codes
S = D("sec_codes")
o = ["# 03 — SEC code matrix", "", DISC, "", AUTH, "", S["note"], "",
     "Common records (File Header, Batch Header, Batch Control, File Control, padding) are shared by every SEC code except where noted (IAT has its own Batch Header). SEC codes differ in the Entry Detail layout, addenda rules and business rules.", "",
     "| Code | Name | Receiver | Direction | Entry layout | Addenda | Coverage | Authority |",
     "| --- | --- | --- | --- | --- | --- | --- | --- |"]
for c in S["codes"]:
    o.append(f"| {c['code']} | {c['name']} | {c['receiver']} | {c['direction']} | {esc(c['entry_layout'])} | {esc(c['addenda'])} | {c['coverage']} | {c['authority']} |")
o += ["", "## Purpose and notes", ""]
for c in S["codes"]:
    o.append(f"- **{c['code']}** — {c['purpose']}." + (f" {c['notes']}" if c["notes"] else ""))
o += ["", "## Entry Detail differences among the detailed codes", "",
      "| Positions | PPD | CCD | WEB / TEL | CIE / MTE |", "| --- | --- | --- | --- | --- |",
      "| 1–39 | Same | Same | Same | Same |",
      "| 40–54 (15) | Individual Identification Number | Identification Number | Individual Identification Number (P2P credit: sending consumer's name) | **Individual Name** |",
      "| 55–76 (22) | Individual Name | Receiving Company Name | Individual Name | **Individual Identification Number** (consumer's account at the biller) |",
      "| 77–78 (2) | Discretionary Data | Discretionary Data | **Payment Type Code** (R / S) | Discretionary Data |",
      "| 79–94 | Same | Same | Same (TEL: 79 always 0) | Same |", "",
      "## Choosing between PPD, CCD, WEB, CIE", "",
      "1. Receiver is a business → CCD (CTX for heavy remittance).",
      "2. A consumer pushes a credit to a biller through bill pay → CIE.",
      "3. A consumer authorized a debit online or in an app → WEB debit; consumer-to-consumer push → WEB credit.",
      "4. Prearranged with a consumer by other means (paper form, employer setup) → PPD.", ""]
write("03_sec_code_matrix.md", o)

# 04 codes and values
o = ["# 04 — Codes and values", "", DISC, "", AUTH, ""]
T = D("transaction_codes")
o += ["## Transaction codes (Entry Detail 2–3)", "", T["rule"], "", "| Code | Account | Meaning | Side | Authority |", "| --- | --- | --- | --- | --- |"]
o += [f"| {c['code']} | {c['account']} | {c['meaning']} | {c['side']} | {c['authority']} |" for c in T["codes"]]
o += ["", "## Service Class Codes (Batch Header 2–4, Batch Control 2–4)", "", "| Code | Meaning | Authority |", "| --- | --- | --- |"]
o += [f"| {c['code']} | {c['meaning']} | {c['authority']} |" for c in D("service_class_codes")["codes"]]
o += ["", "## Required Company Entry Descriptions (Batch Header 54–63)", "", "| Value | Required when | Not for | Effective | Authority |", "| --- | --- | --- | --- | --- |"]
o += [f"| {c['value']} | {esc(c['when'])} | {esc(c.get('not_for',''))} | {c.get('effective','')} | {c['authority']} |" for c in D("company_entry_descriptions")["descriptions"]]
o += ["", "ODFIs are not required to verify PAYROLL/PURCHASE use; RDFIs may use them for fraud monitoring.", ""]
A = D("addenda_types")
o += ["## Addenda type codes (Addenda 2–3)", "", f"Authority: {A['authority']}.", "", "| Type | Used for |", "| --- | --- |"] + [f"| {t['code']} | {t['use']} |" for t in A["types"]]
R = D("return_codes")
o += ["", "## Return reason codes (partial)", "", f"Authority: {R['authority']}. {R['note']} {R['window_rule']}.", "", "| Code | Meaning | Window |", "| --- | --- | --- |"]
o += [f"| {c['code']} | {c['meaning']} | {c['window']} |" for c in R["codes"]]
N = D("noc_codes")
o += ["", "## NOC change codes (partial)", "", f"Authority: {N['authority']}.", "", "| Code | Meaning |", "| --- | --- |"] + [f"| {c['code']} | {c['meaning']} |" for c in N["codes"]]
write("04_codes_and_values.md", o + [""])

# 06 rules
o = ["# 06 — Batching and validation rules", "", DISC, "", AUTH, "",
     "Use these IDs for traceability in requirements and test cases. The 'typical outcome' column is an engineering recommendation; actual handling is institution policy.", "",
     "## Batching rules", "", "| ID | Rule | Statement | Authority | Source |", "| --- | --- | --- | --- | --- |"]
o += [f"| {r['id']} | {r['title']} | {esc(r['rule'])} | {r['authority']} | {r['source']} |" for r in D("batching_rules")["rules"]]
V = D("validation_rules")
o += ["", "## Validation rules", "", "| ID | Check | Statement | Authority | Typical outcome |", "| --- | --- | --- | --- | --- |"]
o += [f"| {r['id']} | {r['title']} | {esc(r['rule'])} | {r['authority']} | {r['typical_outcome']} |" for r in V["rules"]]
o += ["", "## Control calculations", "",
      "- **Entry/Addenda Count** = number of type 6 + type 7 records (batch: in the batch; file: in the file). Never headers, controls or padding.",
      "- **Entry Hash** = Σ of the 8-digit Receiving DFI Identification (Entry Detail 4–11) of every type 6 record; keep the rightmost 10 digits. File hash = Σ batch hashes, rightmost 10. Addenda excluded.",
      "- **Total Debit / Credit** = Σ amounts (cents) by transaction-code side (2nd digit 5–9 debit, 1–4 credit). Prenotes add 0.",
      "- **Block Count** = total lines including padding ÷ 10. Padding = all-9 records after the File Control to reach a multiple of 10.",
      "- **Worked example:** RDFI IDs 09100001 + 09100001 + 02100002 = 20300004 → hash `0020300004`. A 12-digit sum 123456789012 → `3456789012`.", ""]
write("06_rules_and_controls.md", o)
print("generated 02, 03, 04, 06")
