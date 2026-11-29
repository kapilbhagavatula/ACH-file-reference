"""Generates data/scenarios.json: 10 batching scenarios whose records, totals and hashes are computed, not typed."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from achlib import make_file, validate, ROOT

E = lambda tc, rdfi, acct, amt, id_, name, **k: dict(tc=tc, rdfi=rdfi, acct=acct, amt=amt, id=id_, name=name, **k)
ACME = dict(company="ACME CORP", company_id="1123456789")
NW = dict(company="NORTHWIND SUPPLY", company_id="1987654321")
GAS = dict(company="CITY GAS CO", company_id="1555000111")
pay = [E("22", "09100001", "4433221100", 245050, "EMP0042", "MARIA GARCIA"),
       E("32", "07300002", "9988776655", 198725, "EMP0057", "JAMES OKAFOR"),
       E("22", "05300003", "1200345", 310000, "EMP0101", "LENA PARK")]

S = []
def sc(n, title, question, batches, grouping, reasoning, fields, controls, override=None, authority="PUB (batch key, controls) + ILL (data)"):
    S.append(dict(n=n, title=title, question=question, batches=batches, grouping=grouping, reasoning=reasoning,
                  fields=fields, controls=controls, override=override, authority=authority))

sc(1, "One originator, one SEC code, one batch",
   "ACME pays three employees on the same date.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=pay)],
   "One batch: PPD · PAYROLL · Nov 27 · Company ID 1123456789.",
   "All four batch-key values (BAT-001) are the same, and every entry is a credit, so Service Class 220 fits (BAT-003).",
   "BH 2–4 = 220; BH 51–53 = PPD; BH 54–63 = PAYROLL; BH 70–75 = 261127.",
   "Count 3, hash = 09100001 + 07300002 + 05300003, credits = $7,537.75, debits = 0.")
sc(2, "One originator, multiple SEC codes",
   "ACME pays payroll (to consumers) and collects an invoice from a business customer on the same date.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=pay[:2]),
    dict(scc="225", sec="CCD", desc="INVOICE", eff="261127", **ACME,
         entries=[E("27", "04400004", "501234567", 1250000, "INV20261188", "CONTOSO PARTS INC", addenda="RMR*IV*2026-1188**12500.00\\")])],
   "Two batches: PPD/PAYROLL and CCD/INVOICE.",
   "The SEC code differs (and so does the description), so they cannot share a batch (BAT-001, BAT-002). Same Originator, so both batches carry the same Company ID.",
   "Batch 1 BH 51–53 = PPD; batch 2 BH 51–53 = CCD; batch 2 entry 79 = 1 with a 05 addenda.",
   "Batch 2 count = 2 (entry + addenda); file count = 4; file hash = sum of both batch hashes.")
sc(3, "One originator, different effective entry dates",
   "ACME runs regular payroll for Nov 27 and an off-cycle bonus for Nov 30.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=pay[:2]),
    dict(scc="220", sec="PPD", desc="PAYROLL", eff="261130", **ACME, entries=[E("22", "05300003", "1200345", 50000, "EMP0101", "LENA PARK")])],
   "Two batches, identical except BH 70–75.",
   "Effective Entry Date is part of the batch key (BAT-001). A bonus is still compensation, so both use PAYROLL.",
   "Batch 1 BH 70–75 = 261127; batch 2 = 261130.",
   "Each batch reconciles independently; file totals add both.")
sc(4, "Multiple originators consolidated into one file",
   "The ODFI sends one file holding batches for three customers.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=pay[:1]),
    dict(scc="220", sec="CCD", desc="VENDOR PAY", eff="261127", **NW, entries=[E("22", "06100005", "3300441", 87500, "PO77812", "BRIGHT TOOLS LLC")]),
    dict(scc="225", sec="PPD", desc="GAS BILL", eff="261127", **GAS, entries=[E("27", "07300002", "9988776655", 13499, "ACCT55120", "JAMES OKAFOR"),
                                                                            E("27", "09100001", "4433221100", 9870, "ACCT55133", "MARIA GARCIA")])],
   "Three batches, one per Originator, one File Header and File Control.",
   "Company Identification is part of the batch key, so each Originator has its own batches (BAT-005). The File Header names the sending bank and destination, not the Originators.",
   "Each BH 41–50 differs; BH 80–87 (ODFI) is the same; trace sequence continues across batches (BAT-010, common practice).",
   "Batch numbers 1–3; file batch count 3; file debits come only from CITY GAS, credits from the other two.")
sc(5, "Mixed debit and credit entries",
   "NORTHWIND settles with a trading partner: one credit and one debit on the same date, same description.",
   [dict(scc="200", sec="CCD", desc="SETTLEMENT", eff="261127", **NW, entries=[E("22", "06100005", "3300441", 40000, "SET1127", "BRIGHT TOOLS LLC"),
                                                                              E("27", "04400004", "501234567", 15000, "SET1127", "CONTOSO PARTS INC")])],
   "One batch with Service Class 200 (mixed). Alternative: split into a 220 and a 225 batch if the ODFI prefers.",
   "Debit and credit share the batch key, so they may share a batch only under 200 (BAT-003). Splitting is an institution choice (BAT-004, REC).",
   "BH 2–4 = 200; entry codes 22 and 27.",
   "Batch debits $150.00 and credits $400.00 are both non-zero.")
sc(6, "Separate batches for different company entry descriptions",
   "ACME pays wages and reimburses employee expenses on the same date.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=pay[:1]),
    dict(scc="220", sec="PPD", desc="EXP REIMB", eff="261127", **ACME, entries=[E("22", "09100001", "4433221100", 12345, "EMP0042", "MARIA GARCIA")])],
   "Two batches: PAYROLL and EXP REIMB.",
   "The description is part of the batch key (BAT-001), and expense reimbursements are expressly excluded from PAYROLL (data/company_entry_descriptions.json).",
   "BH 54–63 = PAYROLL vs EXP REIMB.",
   "The same employee appears in both batches; that's fine, each entry has its own trace number.")
sc(7, "Batch totals that do not reconcile",
   "A batch control states a credit total that doesn't match the entries.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=pay[:2])],
   "Same single batch as scenario 1 (2 entries).",
   "The Batch Control credit total was keyed as $4,437.00 instead of the computed $4,437.75.",
   "BC 33–44 (Total Credit Entry Dollar Amount).",
   "Validation flags VR-012. Here the File Control was built from the actual entries, so a check that adds up the stated Batch Controls would also disagree with it. Typical outcome: the batch or file is rejected (institution policy).",
   override=dict(batch=1, field="credit", value=443700))
sc(8, "File totals that do not reconcile",
   "Every batch reconciles, but the File Control hash was copied from batch 1 only.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=pay[:1]),
    dict(scc="220", sec="CCD", desc="VENDOR PAY", eff="261127", **NW, entries=[E("22", "06100005", "3300441", 87500, "PO77812", "BRIGHT TOOLS LLC")])],
   "Two valid batches.",
   "File Control hash must equal the sum of all batch hashes (BAT-009).",
   "FC 22–31 (Entry Hash).",
   "Validation flags VR-015 on the File Control; typical outcome is file rejection.",
   override=dict(file="hash", value="9100001"))
sc(9, "Incorrect Service Class Code",
   "A credits-only (220) batch accidentally contains a debit.",
   [dict(scc="220", sec="PPD", desc="PAYROLL", eff="261127", **ACME, entries=[pay[0], E("27", "07300002", "9988776655", 5000, "EMP0057", "JAMES OKAFOR")])],
   "Should be either 200, or two batches (220 for the credit, 225 for the debit).",
   "220 allows only credit-side codes (BAT-003, VR-020). Also check the business purpose: debiting an employee under PAYROLL is unusual and may need its own description.",
   "BH 2–4 and BC 2–4 = 220; entry 2 transaction code 27.",
   "Totals reconcile, so only the service-class check catches it.")
sc(10, "Incorrect entry/addenda count and hash",
   "The batch control was generated before an addenda and a late entry were added.",
   [dict(scc="225", sec="CCD", desc="INVOICE", eff="261127", **ACME,
         entries=[E("27", "04400004", "501234567", 1250000, "INV20261188", "CONTOSO PARTS INC", addenda="RMR*IV*2026-1188**12500.00\\"),
                  E("27", "06100005", "3300441", 22000, "INV20261190", "BRIGHT TOOLS LLC")])],
   "One CCD batch with 2 entries and 1 addenda (count should be 3).",
   "Count must include type 7 records (BAT-008); hash must include every entry's RDFI ID.",
   "BC 5–10 and BC 11–20.",
   "Validation flags VR-010 (count 000001 vs 000003) and VR-011 (hash missing the late entry).",
   override=[dict(batch=1, field="count", value=1), dict(batch=1, field="hash", value="4400004")])

money = lambda c: f"${c/100:,.2f}"
out = ["# 05 — Batching scenarios",
       "",
       "> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. All records, names, routing and account numbers are fictional. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.",
       "",
       "Every record, count, total and hash below was generated and checked by `tools/gen_scenarios.py` using the shared field definitions. Rule IDs (BAT-, VR-) refer to `data/batching_rules.json` and `data/validation_rules.json`. Origin/destination in File Headers are sample values.",
       ""]
for s in S:
    lines, summ = make_file(s["batches"], override=s["override"])
    findings = validate(lines)
    neg = s["override"] is not None or s["n"] == 9
    assert bool(findings) == neg, (s["n"], findings)
    out += [f"## Scenario {s['n']} — {s['title']}", "", f"**Situation:** {s['question']}", "",
            f"**Grouping:** {s['grouping']}", "", f"**Why:** {s['reasoning']}", "",
            f"**Fields involved:** {s['fields']}", "", f"**Control-total implications:** {s['controls']}", "",
            "| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |",
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for b in summ["batches"]:
        out.append(f"| {b['batch']} | {b['company']} | {b['sec']} | {b['desc']} | {b['eff']} | {b['scc']} | {b['entries']} | {b['entry_addenda_count']} | {b['hash']} | {money(b['debits'])} | {money(b['credits'])} |")
    fz = summ["file"]
    out += ["", f"File: {fz['batch_count']} batch(es), {fz['entry_addenda_count']} entry/addenda records, hash {fz['hash']}, debits {money(fz['debits'])}, credits {money(fz['credits'])}, {fz['lines']} lines = block count {fz['block_count']}." + (" (Computed values; the file below deliberately states some differently.)" if neg else ""),
            "", "```", *lines, "```", ""]
    if findings:
        out += ["**Validation findings:**", ""] + [f"- {r}: {m}" for r, m in findings] + [""]
    else:
        out += ["**Validation findings:** none — all lengths, check digits, counts, hashes, totals and padding reconcile.", ""]
    out += [f"*Authority: {s['authority']}.*", ""]
import json
js = []
for s_ in S:
    lines_, summ_ = make_file(s_["batches"], override=s_["override"])
    js.append(dict(n=s_["n"], title=s_["title"], situation=s_["question"], grouping=s_["grouping"], why=s_["reasoning"], fields=s_["fields"],
                   controls=s_["controls"], negative=bool(validate(lines_)), findings=[dict(rule=r, message=m) for r, m in validate(lines_)],
                   summary=summ_, lines=lines_))
json.dump(dict(schema="ach-file-intelligence/scenarios@1", generated="2026-11-29", note="All data fictional (ILL). Generated by tools/gen_scenarios.py.", scenarios=js),
          open(os.path.join(ROOT, "data", "scenarios.json"), "w"), indent=1, ensure_ascii=False)
print("wrote data/scenarios.json", len(S), "scenarios")
