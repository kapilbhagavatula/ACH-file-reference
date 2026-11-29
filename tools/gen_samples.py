"""Builds data/samples.json: every sample record shown on the site, generated from the field data so each is exactly 94 characters."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from achlib import build, check_digit, make_file, validate, ROOT

S = {}
def add(key, title, lines, note=""):
    assert all(len(l) == 94 for l in lines), key
    S[key] = dict(title=title, note=note, lines=lines)

# Complete three-batch sample file (PPD payroll + CCD collection + WEB purchase)
full, summ = make_file([
    dict(scc="220", sec="PPD", desc="PAYROLL", ddate="NOV 25", eff="261125", company="ACME CORP", company_id="1123456789", entries=[
        dict(tc="22", rdfi="09100001", acct="4433221100", amt=245050, id="EMP0042", name="MARIA GARCIA"),
        dict(tc="32", rdfi="07300002", acct="9988776655", amt=198725, id="EMP0057", name="JAMES OKAFOR", addenda="PAY PERIOD 11/08-11/21 NET PAY")]),
    dict(scc="225", sec="CCD", desc="INVOICE", ddate="NOV 25", eff="261125", company="ACME CORP", company_id="1123456789", entries=[
        dict(tc="27", rdfi="05300003", acct="501234567", amt=1250000, id="INV20261188", name="NORTHWIND SUPPLY LLC", addenda="RMR*IV*2026-1188**12500.00\\")]),
    dict(scc="225", sec="WEB", desc="PURCHASE", eff="261125", company="ACME CORP", company_id="1123456789", entries=[
        dict(tc="27", rdfi="04400004", acct="7700112233", amt=8999, id="ORD558812", name="PRIYA SHAH", pt="S")]),
], date="261124", time="2015", origin_name="ACME CORP", dest_name="SAMPLE BANK")
assert not validate(full)
add("full_file", "Complete sample file: three batches, 20 lines", full)
add("file_header", "File Header", [full[0]])
add("batch_header_ppd", "Batch Header — PPD payroll", [full[1]])
add("entry_ppd", "Entry Detail — PPD credit", [full[2]])
add("entry_with_addenda", "Entry with its 05 addenda", full[3:5])
add("batch_control", "Batch Control — batch 1", [full[5]])
add("file_control", "File Control", [full[13]])
add("entry_web", "Entry Detail — WEB debit", [full[11]])

# Seven same-day file headers for a high-volume bank (Fed routing is a placeholder)
hdr = []
for i, t in enumerate(["0200", "0600", "0930", "1200", "1430", "1700", "2100"]):
    hdr.append(build("FH", ["1", "01", " FFFFFFFFF", " 123456780", "261125", t, "ABCDEFG"[i], "094", "10", "1",
                            "FEDERAL RESERVE BANK", "DIGITAL FIRST BANK", "DFB" + str(i + 1).zfill(5)]))
add("seven_headers", "Seven File Headers sent to the Fed on one day", hdr,
    "FFFFFFFFF is a placeholder: the real Federal Reserve routing number comes from each bank's FedACH setup.")

# Four-digit account number
add("short_account", "A 4-digit account number, left-justified", [
    build("ED_PPD_CCD", ["6", "22", "09100001", 9, "1234", 245050, "EMP0042", "MARIA GARCIA", "", 0, "123456780000001"])])

# CIE
add("cie", "CIE batch header and entry", [
    build("BH", ["5", "220", "BILLPAY SVC", "", "1987654321", "CIE", "BILL PMT", "", "261125", "", "1", "12345678", 1]),
    build("ED_CIE", ["6", "22", "06100005", check_digit("06100005"), "1000200030", 15475, "SHAH PRIYA", "4417-0098-2231", "", 0, "123456780000001"])])

# Return (99) and NOC (98) addenda for the entry with trace 123456780000001 sent to RDFI 09100001
add("return_addenda", "Return of the first payroll entry (R03): entry detail and type 99 addenda", [
    build("ED_PPD_CCD", ["6", "21", "12345678", check_digit("12345678"), "4433221100", 245050, "EMP0042", "MARIA GARCIA", "", 1, "091000010000001"]),
    build("AD99", ["7", "99", "R03", "123456780000001", "", "09100001", "", "091000010000001"])],
    "The entry is copied from the original except: transaction code 22 → 21 (return of a checking credit), positions 4–12 now hold the original ODFI (12345678 + check digit), and the returning bank's own trace number. Positions 80–94 of the addenda show the return entry's own trace number, as bank file specifications commonly do; Nacha's public mapping guide shows this field as 'leave blank'. Confirm with your ACH processor.")
add("noc_addenda", "NOC addenda (type 98) — C01, corrected account number", [
    build("AD98", ["7", "98", "C01", "123456780000001", "", "09100001", "1234567890", "", "091000010000002"])],
    "The corrected account number sits left-justified in positions 36–64.")

json.dump(dict(schema="ach-file-intelligence/samples@1", generated="2026-11-29", note="All data fictional (ILL).",
               summary_full_file=summ, samples=S), open(os.path.join(ROOT, "data", "samples.json"), "w"), indent=1, ensure_ascii=False)
print(len(S), "samples")
