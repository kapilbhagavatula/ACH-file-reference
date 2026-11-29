# ACH File Intelligence (Nacha File Reference)

*Understand. Structure. Batch. Validate.*

A living, searchable reference to the Nacha ACH file format: a narrative guide, field reference, SEC code explorer, batching scenarios, return and NOC code titles, a record decoder and an entry builder.

> **Disclaimer.** Directional reference based on publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not the Nacha Operating Rules and not legal or compliance advice. Must be reviewed and approved by qualified Nacha experts (e.g., Accredited ACH Professionals, AAPs) before use. The author accepts no responsibility for any use, misuse, error or omission. All examples are fictional.

## Content policy

- **Public sources only.** The Nacha ACH Guide for Developers, other free pages and PDFs on nacha.org, and Federal Reserve public pages (frbservices.org). Nothing is copied from the licensed Nacha Operating Rules.
- **Field-level detail for four SEC codes only:** PPD, CCD, WEB and CIE, plus the 05 addenda and the return (99) and NOC (98) addenda. All 23 SEC codes Nacha defines are described by purpose.
- **Return and NOC codes:** titles as published in Nacha's public ISO 20022 mapping guide. Return (99) and NOC (98) addenda layouts come from that same free guide. Return windows and dishonored-return layouts are not reproduced.
- **Transaction codes:** the full list. Codes beyond the Developer Guide's eight come from the U.S. Treasury Fiscal Service data registry (public domain).
- Every statement carries a source label: PUB (public Nacha), FED (Federal Reserve), GOV (U.S. government, public domain), REC (common practice), ILL (illustrative), UNV (unverified interpretation).

## Repository layout

| Folder / file | Purpose |
| --- | --- |
| `index.html` | The interactive site (reads `content/` and `data/` at load) |
| `reference.html` | The whole reference on one plain page, no JavaScript. Point ChatGPT or other AI tools here |
| `reference.md` | Same content as Markdown |
| `llms.txt` | Short index for AI tools, pointing to the files above |
| `content/` | Guide chapters 01–09 and the About page (Markdown) |
| `data/` | Source of truth: record layouts, SEC codes, code lists, batching and validation rules, samples, scenarios (JSON) |
| `tools/` | `achlib.py` (build/validate records), sample and scenario generators, `build_static.py`, `test_knowledge.py` |
| `project/` | Project context, decisions, catalog, sources, changelog, open questions |
| `archive/` | Earlier material kept for history |

## Making a change

1. Edit the relevant file in `content/` (wording) or `data/` (fields, codes, rules).
2. If you changed samples or scenarios: `python tools/gen_samples.py` and `python tools/gen_scenarios.py`.
3. Run `python tools/test_knowledge.py`. It must say "All checks passed."
4. Rebuild the one-page edition: `python tools/build_static.py` (needs `pip install markdown`).
5. Commit everything, including `reference.html`, `reference.md` and `llms.txt`.

GitHub Pages refreshes within a few minutes; hard-refresh (Ctrl+F5 / Cmd+Shift+R) if you still see the old version.

## Using it with ChatGPT

Ask ChatGPT to read `https://<your-username>.github.io/ACH-file-reference/reference.html` and answer from it, citing field IDs (e.g., BH-07) and source labels. That page needs no JavaScript, so it can be read by tools that don't run scripts.

## Using the site

- Press `/` to search field names, positions (`55-76`), codes (`R03`, `PAYROLL`) or anything else.
- **Decode**: paste a record or a whole file. Each record type is coloured, any field can be clicked for its meaning, and the file is checked for line length, routing check digits, addenda flags, counts, entry hash, totals, block count and padding.
- **Build an entry**: assembles a 94-character Entry Detail for PPD, CCD, WEB or CIE.

## Previewing locally

Browsers block `index.html` from reading local files when opened straight from disk. Run `python -m http.server` in the repo folder and open `http://localhost:8000/`, or just open `reference.html`, which works from disk.
