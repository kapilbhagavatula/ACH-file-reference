"""Renders dist/ACH_File_Intelligence_Knowledge_Pack_v*.md to PDF (needs Node with `marked`, and Playwright + Chrome)."""
import glob, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
md = sorted(glob.glob(os.path.join(ROOT, "dist", "ACH_File_Intelligence_Knowledge_Pack_v*.md")))[-1]
html_path = md[:-3] + ".html"; pdf_path = md[:-3] + ".pdf"
marked_dir = sys.argv[1] if len(sys.argv) > 1 else "marked"
body = subprocess.run(["node", "-e", f"const m=require('{marked_dir}');process.stdout.write(m.parse(require('fs').readFileSync(process.argv[1],'utf8')))", md],
                      capture_output=True, text=True, check=True).stdout
css = """
@page{size:Letter;margin:16mm 14mm 18mm}
body{font:9.5pt/1.45 Inter,'Helvetica Neue',Arial,sans-serif;color:#0b1f2a}
h1{font-size:19pt;color:#06222e;margin:0 0 8pt;border-bottom:2px solid #0a8486;padding-bottom:4pt}
h2{font-size:14pt;color:#06222e;margin:14pt 0 6pt}
h3{font-size:11.5pt;color:#0a6e70;margin:12pt 0 4pt}
h4,h5{font-size:10pt;margin:10pt 0 3pt}
p,li{orphans:3;widows:3}
table{border-collapse:collapse;width:100%;margin:6pt 0 10pt;font-size:7.8pt;page-break-inside:auto}
tr{page-break-inside:avoid}
th,td{border:0.5pt solid #b6cdd6;padding:2.5pt 4pt;text-align:left;vertical-align:top}
th{background:#e4f1f5}
code{font:7.8pt 'JetBrains Mono','DejaVu Sans Mono',monospace;background:#eef5f8;padding:0 2pt}
pre{background:#f4f9fb;border:0.5pt solid #b6cdd6;padding:5pt;font-size:6.6pt;line-height:1.35;white-space:pre;overflow:hidden;page-break-inside:avoid}
pre code{background:none;padding:0;font-size:6.6pt}
blockquote{margin:6pt 0;padding:4pt 8pt;border-left:3pt solid #c8135a;background:#fdf1f5;font-size:8.6pt}
.pb{page-break-before:always}
"""
open(html_path, "w").write(f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>ACH File Intelligence Knowledge Pack</title><style>{css}</style></head><body>{body}</body></html>")
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(); pg.goto("file://" + html_path)
    pg.pdf(path=pdf_path, format="Letter", print_background=True, display_header_footer=True,
           header_template="<span></span>",
           footer_template="<div style='font-size:7pt;width:100%;padding:0 14mm;color:#5d6f77;display:flex;justify-content:space-between'><span>ACH File Intelligence · directional reference · validate with Nacha experts (AAPs)</span><span><span class='pageNumber'></span>/<span class='totalPages'></span></span></div>",
           margin={"top": "16mm", "bottom": "18mm", "left": "14mm", "right": "14mm"})
    b.close()
os.remove(html_path)
print("wrote", pdf_path)
