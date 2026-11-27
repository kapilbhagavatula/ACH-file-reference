# ACH File Intelligence (Nacha File Reference)

*Understand. Structure. Batch. Validate. Specify.*

A living, searchable reference to the Nacha ACH file format, with a record decoder, entry builder, and a ChatGPT skill pack for writing ACH requirements.

> **Disclaimer.** Directional reference based on publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not the Nacha Operating Rules and not legal or compliance advice. Must be reviewed and approved by qualified Nacha experts (e.g., Accredited ACH Professionals, AAPs) before use. The author accepts no responsibility for any use, misuse, error or omission. All examples are fictional.

## Repository layout

| Folder / file | Purpose |
| --- | --- |
| `index.html`, `nacha-reference.md` | The public website and its reference text |
| `data/` | Source of truth: field definitions, SEC codes, code lists, batching and validation rules (JSON) |
| `knowledge/` | Topic files for the skill; 02–06 are generated from `data/` |
| `skill/` | `SKILL.md` and the plugin brief |
| `tools/` | Generators, tests, the decode/validate CLI, and the pack builder |
| `project/` | Project context, decisions, catalog, sources, changelog, open questions |
| `archive/` | Earlier material kept for history (v1 quiz bank) |

## Build the ChatGPT skill pack

```
python tools/build_pack.py                 # regenerates knowledge, runs tests, builds dist/*.zip and a single .md
python tools/render_pdf.py                 # optional: PDF of the single-file edition (needs Node 'marked', Playwright)
```

Upload `dist/ach-file-intelligence-v<version>.zip` in ChatGPT under Plugins → Skills → Create → Upload from your computer (if your workspace allows skill uploads).

- `nacha-reference.md` is the content, and the only file you edit to add knowledge.
- `index.html` is the page. It reads `nacha-reference.md` every time it loads, so it never needs editing for content changes.
- `gpt-instructions.md` holds the instructions for the ChatGPT Custom GPT that uses the same reference.

## Set up GitHub Pages (one time, about 10 minutes)

1. Create a free account at github.com if you don't have one.
2. Click **+ → New repository**. Name it `nacha-reference`, set it to **Public** (free Pages needs a public repo), and leave **Add a README file** unticked. Click **Create repository**.
3. On the new repo page, click **uploading an existing file**. Drag in `index.html`, `nacha-reference.md`, `README.md` and `gpt-instructions.md`. Click **Commit changes**.
4. Go to **Settings → Pages**. Under **Build and deployment**, set Source to **Deploy from a branch**, Branch to **main** and folder to **/ (root)**. Click **Save**.
5. Wait a minute or two, then refresh the Pages settings. Your link appears at the top: `https://<your-username>.github.io/nacha-reference/`.

Public means anyone with the link can read it. Keep anything confidential or employer-specific out of the file.

## Update the reference (any time)

1. In the repo, click `nacha-reference.md`, then the pencil icon (**Edit**).
2. Add your new material under the right module's `### Q&A` heading. Start each question with `**Q: …**`, then the answer. Tables, bullets and code blocks work as in the existing file.
3. Change the `Last updated:` date near the top.
4. Click **Commit changes**. The page shows the update within a minute or two (refresh with Ctrl+F5 / Cmd+Shift+R if it doesn't).

GitHub keeps every version: click **History** on the file to see or restore any earlier one.

## Set up the ChatGPT Custom GPT

1. In ChatGPT, go to **GPTs → Create** (in a work account your workspace admin must allow GPT creation).
2. Open the **Configure** tab. Name it "Nacha File Reference".
3. Paste the contents of `gpt-instructions.md` into **Instructions**.
4. Under **Knowledge**, upload `nacha-reference.md`.
5. Add conversation starters, for example: "Decode this record: …", "What goes in CIE positions 55–76?", "How do I return an R03?".
6. Save, and share within your workspace if you want your team to use it.

After you update `nacha-reference.md` on GitHub, download it (the **Download raw file** button on the file page) and re-upload it to the GPT's Knowledge, replacing the old copy.

## Using the page

- Press `/` to jump to search. Search field names, positions (`55-76`), codes (`R03`, `PAYROLL`) or anything else.
- Paste one record or a whole file into **Decode**. It colours each record type, explains any field you click, and checks line lengths, routing check digits, addenda flags, batch counts, hashes, totals, block count and padding.
- **Build an entry** assembles a 94-character Entry Detail for PPD, CCD, WEB or CIE and flags common mistakes.
- Any sample record in the reference has a **Decode** button.

## Previewing on your own computer

Opening `index.html` straight from your disk can't read the `.md` file (browsers block it). The page will offer a file picker: choose `nacha-reference.md` to preview. On GitHub Pages it loads by itself.

## Sources

Content comes from official Nacha sources (the ACH Guide for Developers and nacha.org), with a few FedACH-specific points from the Federal Reserve's frbservices.org. Items marked "Rules Appendix Three" come from the Nacha Operating Rules; confirm them against the current Rules.
