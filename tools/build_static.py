"""Builds the no-JavaScript, one-page edition of the site for AI assistants (e.g. ChatGPT) and printing.

Outputs (repo root): reference.md, reference.html, llms.txt — all generated from content/*.md and data/*.json.
Run: python tools/build_static.py   (needs the `markdown` package: pip install markdown)
"""
import datetime, html, json, os, re
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
J = lambda n: json.load(open(os.path.join(ROOT, "data", n + ".json")))
SITE = "https://kapilbhagavatula.github.io/ACH-file-reference/"
TODAY = datetime.date.today().isoformat()
L = {r["id"]: r for r in J("record_layouts")["records"]}
SMP = J("samples")["samples"]
TAGS = {"PUB": "public Nacha guidance", "FED": "Federal Reserve public material", "GOV": "U.S. government public-domain material (e.g. Treasury Fiscal Service)", "REC": "common practice, not a Nacha rule",
        "UNV": "unverified interpretation", "ILL": "illustrative"}
cell = lambda s: str(s or "").replace("|", "\\|").replace("\n", " ")


def field_table(rid):
    r = L[rid]
    rows = ["| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for f in r["fields"]:
        meaning = f["description"] + (" " + "; ".join(f["permitted_values"]) if f.get("permitted_values") else "") + (" Format: " + f["format"] if f.get("format") else "")
        rows.append(f"| {f['id']} | {f['positions']} | {f['length']} | {cell(f['name'])} | {f['data_type']} | {f['requirement']} | {cell(meaning)} | {('`'+cell(f['example'])+'`') if f.get('example') else ''} |")
    return f"**{r['title']}** (record type `{r['record_type_code']}`; applies to {', '.join(r['applies_to'])})\n\n" + "\n".join(rows)


def sample(key):
    s = SMP[key]
    return f"*{s['title']}:*\n\n```\n" + "\n".join(s["lines"]) + "\n```" + (f"\n\n{s['note']}" if s.get("note") else "")


def expand(t):
    t = re.sub(r"\{\{fields:([A-Z0-9_]+)\}\}", lambda m: field_table(m.group(1)), t)
    t = re.sub(r"\{\{sample:([a-z0-9_]+)\}\}", lambda m: sample(m.group(1)), t)
    t = re.sub(r"\{(PUB|FED|GOV|REC|UNV|ILL)\}", lambda m: f"[{m.group(1)}]", t)
    t = re.sub(r"\]\(#([a-z0-9-]+)\)", lambda m: f"]({SITE}#{m.group(1)})", t)
    return "\n".join(("#" + l) if l.startswith("#") else l for l in t.split("\n"))


out = [f"# ACH File Intelligence — full reference",
       "",
       f"Single-page edition of {SITE} · generated {TODAY}",
       "",
       "> **Disclaimer.** Directional reference based on publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. "
       "Not the Nacha Operating Rules and not legal or compliance advice. Content that exists only in the licensed Operating Rules is deliberately not reproduced. "
       "Must be reviewed and approved by qualified Nacha experts (e.g., Accredited ACH Professionals, AAPs) before use. The author accepts no responsibility for any use, misuse, error or omission. All examples are fictional.",
       "",
       "Source labels in brackets: " + "; ".join(f"[{k}] {v}" for k, v in TAGS.items()) + ". Positions are 1-based and inclusive; every record is 94 characters. Field IDs (e.g. BH-07) are stable for citation.",
       "",
       "## Contents",
       "",
       "Part 1 — Guide (9 chapters) · Part 2 — Record layouts · Part 3 — SEC codes · Part 4 — Codes and values · Part 5 — Batching rules and scenarios · Part 6 — Validation rules · Part 7 — Return and NOC codes · Part 8 — Sources",
       "", "## Part 1 — Guide", ""]
cdir = os.path.join(ROOT, "content")
for fn in sorted(f for f in os.listdir(cdir) if f[0].isdigit()):
    out += [expand(open(os.path.join(cdir, fn)).read()), ""]

out += ["## Part 2 — Record layouts", ""] + [field_table(rid) + "\n" for rid in L]

S = J("sec_codes")
out += ["## Part 3 — SEC codes", "", S["note"], "", "| Code | Name | Purpose | Receiver | Direction | Coverage | Addenda |", "| --- | --- | --- | --- | --- | --- | --- |"]
out += [f"| {c['code']} | {cell(c['name'])} | {cell(c['purpose'])} | {c['receiver']} | {c['direction']} | {c['coverage']} | {cell(c['addenda'])} |" for c in S["codes"]]

T = J("transaction_codes")
out += ["", "## Part 4 — Codes and values", "", "### Transaction codes", "", T["rule"], "", "| Code | Account | Kind | Meaning | Side | Source |", "| --- | --- | --- | --- | --- | --- |"]
out += [f"| {c['code']} | {c['account']} | {c['kind']} | {cell(c['meaning'])} | {c['side']} | {c['authority']} |" for c in T["codes"]]
out += ["", "### Service Class Codes", "", "| Code | Meaning |", "| --- | --- |"] + [f"| {c['code']} | {c['meaning']} |" for c in J("service_class_codes")["codes"]]
out += ["", "### Required Company Entry Descriptions", "", "| Value | Required when | Not for | Effective |", "| --- | --- | --- | --- |"]
out += [f"| {c['value']} | {cell(c['when'])} | {cell(c.get('not_for',''))} | {c.get('effective','')} |" for c in J("company_entry_descriptions")["descriptions"]]

B = J("batching_rules")
out += ["", "## Part 5 — Batching rules and scenarios", "", "| ID | Rule | Statement | Source |", "| --- | --- | --- | --- |"]
out += [f"| {r['id']} | {cell(r['title'])} | {cell(r['rule'])} | {r['authority']} |" for r in B["rules"]]
for s in J("scenarios")["scenarios"]:
    out += ["", f"### Scenario {s['n']} — {s['title']}", "", f"**Situation:** {s['situation']} **Grouping:** {s['grouping']} **Why:** {s['why']} **Controls:** {s['controls']}", "",
            "```", *s["lines"], "```", ""]
    out += [f"- {f['rule']}: {f['message']}" for f in s["findings"]] or ["Validation: all counts, hashes, totals and padding reconcile."]

V = J("validation_rules")
out += ["", "## Part 6 — Validation rules", "", V.get("note", ""), "", "| ID | Check | Statement | Typical outcome |", "| --- | --- | --- | --- |"]
out += [f"| {r['id']} | {cell(r['title'])} | {cell(r['rule'])} | {cell(r['typical_outcome'])} |" for r in V["rules"]]

R, N = J("return_codes"), J("noc_codes")
out += ["", "## Part 7 — Return and NOC codes", "", R["note"], "", "| Code | Title (Nacha) | Category |", "| --- | --- | --- |"]
out += [f"| {c['code']} | {cell(c['title'])} | {c['category']} |" for c in R["codes"]]
out += ["", N["note"], "", "| Code | Title |", "| --- | --- |"] + [f"| {c['code']} | {cell(c['title'])} |" for c in N["codes"]]

about = open(os.path.join(cdir, "about.md")).read()
out += ["", "## Part 8 — Sources", "", about[about.index("| Source | Used for |"):]]

md_text = "\n".join(out)
open(os.path.join(ROOT, "reference.md"), "w").write(md_text)

body = markdown.markdown(md_text, extensions=["tables", "fenced_code"])
css = """body{font:16px/1.6 -apple-system,'Segoe UI',Inter,Arial,sans-serif;color:#0e1726;max-width:980px;margin:0 auto;padding:28px 20px 80px;background:#fff}
h1{font-size:30px;margin:0 0 6px}h2{font-size:24px;margin:44px 0 10px;padding-top:12px;border-top:2px solid #0b1b2e}h3{font-size:19px;margin:30px 0 8px}h4{font-size:16px;margin:22px 0 6px}
table{border-collapse:collapse;width:100%;margin:12px 0 20px;font-size:14px;display:block;overflow-x:auto}th,td{border:1px solid #d6dee7;padding:6px 9px;text-align:left;vertical-align:top}th{background:#eef3f7}
pre{background:#f5f8fa;border:1px solid #d6dee7;border-radius:8px;padding:12px;overflow-x:auto;font-size:12.5px;line-height:1.5}code{font-family:'JetBrains Mono',Menlo,Consolas,monospace;font-size:.9em}
blockquote{margin:16px 0;padding:10px 16px;border-left:4px solid #0d8f83;background:#f2faf9}a{color:#0a6b62}"""
page = (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
        f"<title>ACH File Intelligence — full reference</title><meta name='description' content='Single-page, plain-HTML edition of the ACH File Intelligence reference to the Nacha ACH file format.'>"
        f"<style>{css}</style></head><body><p><a href='./'>← Interactive site</a> · <a href='reference.md'>Markdown version</a></p>{body}</body></html>")
open(os.path.join(ROOT, "reference.html"), "w").write(page)

open(os.path.join(ROOT, "llms.txt"), "w").write(f"""# ACH File Intelligence

> A field-level reference to the Nacha ACH file format (File Header, Batch Header, Entry Detail for PPD/CCD/WEB/CIE, 05 addenda, return (99) and NOC (98) addenda, Batch and File Control, padding), batching rules and scenarios, control-total calculations, all 23 SEC codes by purpose, and Nacha return and NOC code titles. Built only from publicly available Nacha information (Nacha ACH Guide for Developers, nacha.org) and Federal Reserve public pages. Directional reference; validate with Nacha experts. All examples fictional.

## Full text (read this)

- [Full reference, plain HTML]({SITE}reference.html): everything on one page, no JavaScript required
- [Full reference, Markdown]({SITE}reference.md)

## Structured data

- [Record layouts]({SITE}data/record_layouts.json): every field with ID, positions, length, type, requirement, meaning
- [SEC codes]({SITE}data/sec_codes.json)
- [Return codes]({SITE}data/return_codes.json) and [NOC codes]({SITE}data/noc_codes.json)
- [Batching rules]({SITE}data/batching_rules.json) and [validation rules]({SITE}data/validation_rules.json)
- [Batching scenarios]({SITE}data/scenarios.json)
""")
print("wrote reference.md, reference.html, llms.txt", len(md_text), "chars")
