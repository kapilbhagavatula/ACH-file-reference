"""Small ACH helper used to build and check examples from data/record_layouts.json.

Everything here is driven by the shared layout data so examples, docs and the
plugin pack can never drift from the field definitions.
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAYOUTS = {r["id"]: r for r in json.load(open(os.path.join(ROOT, "data", "record_layouts.json")))["records"]}
CREDIT, DEBIT = "credit", "debit"


def side(tc):
    return DEBIT if int(str(tc)[1]) >= 5 else CREDIT


def check_digit(r8):
    w = [3, 7, 1, 3, 7, 1, 3, 7]
    return (10 - sum(int(d) * w[i] for i, d in enumerate(r8)) % 10) % 10


def fit(field, value):
    n = field["length"]
    v = "" if value is None else str(value)
    if field["data_type"] == "Blank" or v == "":
        return " " * n
    if field["data_type"] == "Numeric":
        return v.rjust(n, "0")[-n:]
    return v.ljust(n)[:n]


def build(record_id, values):
    fields = LAYOUTS[record_id]["fields"]
    assert len(values) == len(fields), (record_id, len(values), len(fields))
    rec = "".join(fit(f, v) for f, v in zip(fields, values))
    assert len(rec) == 94
    return rec


def entry_layout(sec):
    return {"WEB": "ED_WEB_TEL", "TEL": "ED_WEB_TEL", "CIE": "ED_CIE_MTE", "MTE": "ED_CIE_MTE"}.get(sec, "ED_PPD_CCD")


def make_file(batches, odfi="12345678", dest=" 123456780", origin="1123456789", date="261125", time="0900",
              modifier="A", dest_name="SAMPLE BANK", origin_name="SAMPLE SENDER", override=None):
    """batches: list of dicts {scc, company, company_id, sec, desc, eff, entries:[{tc, rdfi, acct, amt, id, name, pt?, addenda?}]}
    override: optional dict to corrupt computed control values for negative scenarios:
      {'batch': n, 'field': 'count'|'hash'|'debit'|'credit'|'scc', 'value': ...} or {'file': field, 'value': ...}
    Returns (lines, summary)."""
    ovs = override if isinstance(override, list) else ([override] if override else [])
    lines = [build("FH", ["1", "01", dest, origin, date, time, modifier, "094", "10", "1", dest_name, origin_name, ""])]
    seq, f_cnt, f_hash, f_dr, f_cr, summary = 0, 0, 0, 0, 0, []
    for bn, b in enumerate(batches, 1):
        lines.append(build("BH", ["5", b["scc"], b["company"], "", b["company_id"], b["sec"], b["desc"], b.get("ddate", ""),
                                  b["eff"], "", "1", odfi, bn]))
        cnt = h = dr = cr = 0
        for e in b["entries"]:
            seq += 1
            trace = odfi + str(seq).zfill(7)
            ad = 1 if e.get("addenda") else 0
            lay = entry_layout(b["sec"])
            cd = check_digit(e["rdfi"])
            if lay == "ED_CIE_MTE":
                vals = ["6", e["tc"], e["rdfi"], cd, e["acct"], e["amt"], e["name"], e["id"], "", ad, trace]
            elif lay == "ED_WEB_TEL":
                vals = ["6", e["tc"], e["rdfi"], cd, e["acct"], e["amt"], e["id"], e["name"], e.get("pt", "S"), ad, trace]
            else:
                vals = ["6", e["tc"], e["rdfi"], cd, e["acct"], e["amt"], e["id"], e["name"], "", ad, trace]
            lines.append(build(lay, vals))
            cnt += 1
            h += int(e["rdfi"])
            if side(e["tc"]) == DEBIT:
                dr += e["amt"]
            else:
                cr += e["amt"]
            if ad:
                lines.append(build("AD05", ["7", "05", e["addenda"], 1, trace[-7:]]))
                cnt += 1
        vals = {"count": cnt, "hash": str(h)[-10:], "debit": dr, "credit": cr, "scc": b["scc"]}
        for o in ovs:
            if o.get("batch") == bn:
                vals[o["field"]] = o["value"]
        lines.append(build("BC", ["8", vals["scc"], vals["count"], vals["hash"], vals["debit"], vals["credit"], b["company_id"], "", "", odfi, bn]))
        summary.append(dict(batch=bn, company=b["company"], company_id=b["company_id"], sec=b["sec"], desc=b["desc"], eff=b["eff"],
                            scc=b["scc"], entries=len(b["entries"]), entry_addenda_count=cnt, hash=str(h)[-10:].zfill(10), debits=dr, credits=cr))
        f_cnt += cnt; f_hash += h; f_dr += dr; f_cr += cr
    total = len(lines) + 1
    blocks = -(-total // 10)
    fvals = {"batches": len(batches), "blocks": blocks, "count": f_cnt, "hash": str(f_hash)[-10:], "debit": f_dr, "credit": f_cr}
    for o in ovs:
        if "file" in o:
            fvals[o["file"]] = o["value"]
    lines.append(build("FC", ["9", fvals["batches"], fvals["blocks"], fvals["count"], fvals["hash"], fvals["debit"], fvals["credit"], ""]))
    while len(lines) % 10:
        lines.append("9" * 94)
    return lines, dict(batches=summary, file=dict(batch_count=len(batches), block_count=blocks, entry_addenda_count=f_cnt,
                                                  hash=str(f_hash)[-10:].zfill(10), debits=f_dr, credits=f_cr, lines=len(lines)))


def validate(lines):
    """Returns list of (rule_id, message). Empty list = no findings."""
    out = []
    for i, l in enumerate(lines, 1):
        if len(l) != 94:
            out.append(("VR-001", f"Line {i} is {len(l)} characters"))
    if not lines or lines[0][0] != "1":
        out.append(("VR-002", "File does not start with a File Header"))
    b = None; bc = 0; f = dict(cnt=0, h=0, dr=0, cr=0); sec = ""
    fc_seen = False
    for i, l in enumerate(lines, 1):
        t = l[0]
        if fc_seen:
            if l != "9" * 94:
                out.append(("VR-017", f"Line {i}: non-padding record after File Control"))
            continue
        if t == "1" and i == 1:
            if l[1:3] != "01" or l[34:37] != "094" or l[37:39] != "10" or l[39] != "1":
                out.append(("VR-003", "File Header constants wrong"))
        elif t == "5":
            if b:
                out.append(("VR-002", f"Line {i}: batch header before previous batch control"))
            sec = l[50:53]
            b = dict(scc=l[1:4], co=l[40:50], odfi=l[79:87], bn=l[87:94], cnt=0, h=0, dr=0, cr=0, line=i)
        elif t == "6":
            if not b:
                out.append(("VR-002", f"Line {i}: entry outside a batch")); continue
            r8, c, tc = l[3:11], l[11], l[1:3]
            if r8.isdigit() and str(check_digit(r8)) != c:
                out.append(("VR-004", f"Line {i}: check digit {c} should be {check_digit(r8)}"))
            amt = int(l[29:39])
            b["cnt"] += 1; b["h"] += int(r8)
            if side(tc) == DEBIT:
                b["dr"] += amt
                if b["scc"] == "220": out.append(("VR-020", f"Line {i}: debit code {tc} in a 220 (credits-only) batch"))
            else:
                b["cr"] += amt
                if b["scc"] == "225": out.append(("VR-020", f"Line {i}: credit code {tc} in a 225 (debits-only) batch"))
            if sec == "CIE" and side(tc) == DEBIT:
                out.append(("VR-019", f"Line {i}: CIE debit"))
            if l[79:87] != b["odfi"]:
                out.append(("VR-006", f"Line {i}: trace prefix {l[79:87]} ≠ ODFI {b['odfi']}"))
            nxt = lines[i] if i < len(lines) else ""
            if (l[78] == "1") != (nxt[:1] == "7"):
                out.append(("VR-007", f"Line {i}: addenda indicator {l[78]} disagrees with next record"))
        elif t == "7":
            if b: b["cnt"] += 1
        elif t == "8":
            if not b:
                out.append(("VR-002", f"Line {i}: batch control without header")); continue
            bc += 1
            exp = dict(cnt=str(b["cnt"]).zfill(6), h=str(b["h"])[-10:].zfill(10), dr=str(b["dr"]).zfill(12), cr=str(b["cr"]).zfill(12))
            got = dict(cnt=l[4:10], h=l[10:20], dr=l[20:32], cr=l[32:44])
            names = dict(cnt=("VR-010", "entry/addenda count"), h=("VR-011", "entry hash"), dr=("VR-012", "total debits"), cr=("VR-012", "total credits"))
            for k in exp:
                if exp[k] != got[k]:
                    out.append((names[k][0], f"Batch {int(b['bn'])}: {names[k][1]} {got[k]} ≠ computed {exp[k]}"))
            if l[1:4] != b["scc"] or l[44:54] != b["co"] or l[79:87] != b["odfi"] or l[87:94] != b["bn"]:
                out.append(("VR-013", f"Batch {int(b['bn'])}: control does not match header"))
            f["cnt"] += b["cnt"]; f["h"] += b["h"]; f["dr"] += b["dr"]; f["cr"] += b["cr"]
            b = None
        elif t == "9" and l != "9" * 94:
            fc_seen = True
            exp = dict(bat=str(bc).zfill(6), blk=str(-(-len(lines) // 10)).zfill(6), cnt=str(f["cnt"]).zfill(8),
                       h=str(f["h"])[-10:].zfill(10), dr=str(f["dr"]).zfill(12), cr=str(f["cr"]).zfill(12))
            got = dict(bat=l[1:7], blk=l[7:13], cnt=l[13:21], h=l[21:31], dr=l[31:43], cr=l[43:55])
            names = dict(bat=("VR-014", "batch count"), blk=("VR-016", "block count"), cnt=("VR-014", "entry/addenda count"),
                         h=("VR-015", "entry hash"), dr=("VR-015", "total debits"), cr=("VR-015", "total credits"))
            for k in exp:
                if exp[k] != got[k]:
                    out.append((names[k][0], f"File Control: {names[k][1]} {got[k]} ≠ computed {exp[k]}"))
    if len(lines) % 10:
        out.append(("VR-016", f"{len(lines)} lines is not a multiple of 10"))
    return out
