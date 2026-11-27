# Project context — ACH File Intelligence

Last updated: 2026-11-26 · Phase: 1 complete; plugin pack v1.0.0 built

## Vision

Evolve the current GitHub Pages site, "Nacha File Reference", into **ACH File Intelligence**: a specialist ACH file-engineering knowledge platform.

Tagline: *Understand. Structure. Batch. Validate. Specify.*

It explains ACH file structure at field level, makes batching rules and scenarios clear, and generates precise developer requirements and acceptance criteria. It is deliberately **not** a generic banking assistant or a broad payments copilot.

## Two experiences, equal weight

1. **Public website.** A polished, credible ACH file-engineering reference and portfolio showcase, hosted on GitHub Pages.
2. **Plugin Build Pack.** A generator that packages the repository's knowledge into the materials needed to create and maintain a private ACH plugin in the user's ChatGPT workplace account (exact product workflow to be confirmed; see OPEN_QUESTIONS.md).

## Core scope

| Area | What it covers |
| --- | --- |
| File structure | Record types 1, 5, 6, 7, 8, 9 and padding; how file, batch, entry and addenda relate |
| Field reference | Every field: positions, length, type, required/conditional, permitted values, formatting, padding, applicable SEC codes, example, validation, dependencies, control implications, source, verification status, last verified date |
| SEC-code formats | A matrix of every SEC code in the authoritative sources, with status for retired, legacy, restricted or uncommon codes; common records kept separate from SEC-specific entry and addenda variations |
| Batching intelligence | Batch eligibility, Service Class Codes, multiple originators and batches, numbering and trace numbers, control totals, entry hash, file totals, block count, balanced/unbalanced files, padding, invalid scenarios, and 10 worked scenarios |
| ODFI and RDFI perspectives | Outbound construction vs inbound parsing and reconciliation, separating interbank format, institution-specific customer formats and internal processing choices |
| Requirements Studio | Business and functional requirements, field specs, batching rules, validation rules, error scenarios, acceptance criteria, positive/negative/boundary tests, traceability |

## Website sections (target)

Overview · File Structure · Field Reference · SEC Code Explorer · Batching Intelligence · Record Decoder · Entry Builder · Requirements Studio · Plugin Build Pack.

## Disclaimer (applies to all content)

All content is a directional reference based on publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. It must be reviewed and approved by qualified Nacha experts (e.g., Accredited ACH Professionals, AAPs) and the institution's compliance owners before use. The author accepts no responsibility for any use, misuse, error or omission.

## Constraints and guardrails

- **The repository is the long-term source of truth,** not conversation history.
- **Never invent** a field position, length, value or rule. If something can't be verified, say so.
- **Label authority on every rule:** official public Nacha guidance · licensed Rules reference requiring authorized verification · institution-specific policy · engineering recommendation · illustrative example · unverified interpretation.
- **No wholesale reproduction** of the licensed Nacha Operating Rules or other copyrighted material; original explanations and concise factual references only.
- **Fully generic public content:** no employer names, confidential information, employer-specific implementation details or API keys. All banks, companies, routing and account numbers in examples are fictional unless labelled as public reference data.
- **One structured data model** for field definitions, shared by every page and the plugin pack. No separate hand-maintained copies.
- **Incremental change:** preserve existing features and knowledge; refactor rather than rewrite.
- **Out of scope:** Atlassian Forge apps; any Confluence dependency; a connected app or external service for the first knowledge-only plugin.

## Primary sources

- Nacha ACH Guide for Developers: https://achdevguide.nacha.org/ (primary public reference; developer guidance, not a substitute for the full Operating Rules)
- Other nacha.org pages for specific topics
- Federal Reserve (frbservices.org) only for FedACH-specific operational points Nacha does not publish

See SOURCE_REGISTER.md.

## Current state (as audited 2026-11-26)

- Live site: being renamed from `ACH-reference-` to `ACH-reference` (2026-11-26); new URL https://kapilbhagavatula.github.io/ACH-reference/.
- Deployed files: `index.html` (UI + decoder + entry builder + embedded layout data), `nacha-reference.md` (all reference prose), `README.md`, `gpt-instructions.md`.
- Details in KNOWLEDGE_CATALOG.md.

## Delivery phases

1. Audit and preserve ← current
2. Shared knowledge architecture (normalized field data, SEC mappings, source attribution, automated validation)
3. Field reference and batching
4. Requirements Studio
5. Plugin Build Pack
6. Visual refinement
7. Quality assurance (verify positions against sources, test behavior and examples, confirm nothing was lost)
