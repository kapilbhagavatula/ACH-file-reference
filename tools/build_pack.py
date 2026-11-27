"""Builds the ChatGPT plugin/skill pack from the repository's current knowledge.

  python tools/build_pack.py            -> dist/ach-file-intelligence-v<ver>.zip  (Agent Skills folder)
                                           dist/ACH_File_Intelligence_Knowledge_Pack_v<ver>.md  (single file)
Regenerates data-driven knowledge, runs the tests, then packages. PDF rendering is done by tools/render_pdf.py.
"""
import datetime, json, os, shutil, subprocess, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERSION = "1.0.0"
TODAY = datetime.date.today().isoformat()
LAST_SOURCE_CHECK = "2026-11-25"
run = lambda *a: subprocess.run([sys.executable, *a], cwd=ROOT, check=True)

run("tools/gen_scenarios.py"); run("tools/gen_knowledge.py"); run("tools/test_knowledge.py")

layouts = json.load(open(os.path.join(ROOT, "data", "record_layouts.json")))["records"]
fields = [f for r in layouts for f in r["fields"]]
by_auth = {}
for f in fields:
    by_auth[f["authority"]] = by_auth.get(f["authority"], 0) + 1

dist = os.path.join(ROOT, "dist"); name = "ach-file-intelligence"
pack = os.path.join(dist, name)
shutil.rmtree(dist, ignore_errors=True)
os.makedirs(os.path.join(pack, "references")); os.makedirs(os.path.join(pack, "data")); os.makedirs(os.path.join(pack, "scripts"))
shutil.copy(os.path.join(ROOT, "skill", "SKILL.md"), pack)
shutil.copy(os.path.join(ROOT, "skill", "PLUGIN_BRIEF.md"), pack)
for d, sub in (("knowledge", "references"), ("data", "data")):
    for fn in sorted(os.listdir(os.path.join(ROOT, d))):
        shutil.copy(os.path.join(ROOT, d, fn), os.path.join(pack, sub, fn))
for fn in ("achlib.py", "ach_tool.py"):
    shutil.copy(os.path.join(ROOT, "tools", fn), os.path.join(pack, "scripts", fn))

files = sorted(os.path.relpath(os.path.join(dp, f), pack) for dp, _, fs in os.walk(pack) for f in fs) + ["VERSION.md"]
version_md = f"""# Version

| Item | Value |
| --- | --- |
| Knowledge version | {VERSION} |
| Generated | {TODAY} |
| Last source verification | {LAST_SOURCE_CHECK} (drafted from source; field-by-field re-check pending) |
| Fields modeled | {len(fields)} across {len(layouts)} record layouts |
| Fields by authority | {', '.join(f'{k}: {v}' for k, v in sorted(by_auth.items()))} |

## Change summary (v{VERSION})

- First plugin pack. Structured field data with stable IDs; 23-code SEC matrix; transaction, service class, description, addenda, return and NOC codes; 15 batching rules (BAT-###) and 24 validation rules (VR-###); 10 computed batching scenarios; ODFI/RDFI perspectives; Requirements Studio templates with a worked example; original course content and 25 Q&As; decode/validate script.

## Known limitations

- Based on publicly available Nacha information (Nacha ACH Guide for Developers, nacha.org) and a few Federal Reserve pages; not the Nacha Operating Rules.
- {by_auth.get('RULES', 0)} field definitions (return and NOC addenda) and several code lists are marked RULES and need authorized verification.
- CTX, IAT, card-entry and check-conversion layouts are described, not modeled field by field.
- See references/10_sources_and_limitations.md for open questions (Q1–Q11).

## Disclaimer

Directional reference only. Must be reviewed and approved by qualified Nacha experts (e.g., AAPs) and the institution's compliance owners before use. The author accepts no responsibility for any use of this material.

## Files included

""" + "\n".join(f"- {f}" for f in files) + "\n"
open(os.path.join(pack, "VERSION.md"), "w").write(version_md)

zpath = os.path.join(dist, f"{name}-v{VERSION}.zip")
with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
    for f in files:
        z.write(os.path.join(pack, f), os.path.join(name, f))

# single consolidated Markdown (also the source for the PDF)
parts = [f"# ACH File Intelligence — Knowledge Pack v{VERSION}\n\nGenerated {TODAY}. One-file edition of the skill pack: instructions, plugin brief and all knowledge files.\n"]
order = ["references/00_START_HERE.md", "SKILL.md", "PLUGIN_BRIEF.md", "VERSION.md"] + [f"references/{f}" for f in sorted(os.listdir(os.path.join(pack, "references"))) if not f.startswith("00")]
for i, f in enumerate(order):
    t = open(os.path.join(pack, f)).read()
    if t.startswith("---\n"):
        t = t.split("---\n", 2)[2]
    t = "\n".join(("#" + l) if l.startswith("#") else l for l in t.split("\n"))  # demote headings one level
    brk = "" if i == 0 else "<div class=\"pb\"></div>\n\n"
    parts.append(f"\n\n{brk}# {f}\n\n{t}")
single = os.path.join(dist, f"ACH_File_Intelligence_Knowledge_Pack_v{VERSION}.md")
open(single, "w").write("".join(parts))
print("built", zpath, "and", single, f"({len(files)} files)")
