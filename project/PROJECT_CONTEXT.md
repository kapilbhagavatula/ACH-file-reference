# Project context — ACH File Intelligence

Last updated: 2026-11-29 · v1.2.0 (website only; plugin dropped)

## Vision

Evolve the current GitHub Pages site, "Nacha File Reference", into **ACH File Intelligence**: a specialist ACH file-engineering knowledge platform.

Tagline: *Understand. Structure. Batch. Validate.*

It explains ACH file structure at field level, makes batching rules and scenarios clear, and generates precise developer requirements and acceptance criteria. It is deliberately **not** a generic banking assistant or a broad payments copilot.

## One experience

**Public website** on GitHub Pages: an interactive site (`index.html`) plus a one-page, no-JavaScript edition (`reference.html`, `reference.md`, `llms.txt`) that ChatGPT and other AI tools can read directly. The plugin pack was dropped on 2026-11-29.

## Core scope

| Area | What it covers |
| --- | --- |
| File structure | Record types 1, 5, 6, 7, 8, 9 and padding; how file, batch, entry and addenda relate |
| Field reference | Every field: positions, length, type, required/conditional, permitted values, formatting, padding, applicable SEC codes, example, validation, dependencies, control implications, source, verification status, last verified date |
| SEC codes | Field-level detail for PPD, CCD, WEB and CIE (+05 addenda); the other eight codes in the Developer Guide by purpose only |
| Batching intelligence | Batch eligibility, Service Class Codes, multiple originators and batches, numbering and trace numbers, control totals, entry hash, file totals, block count, balanced/unbalanced files, padding, invalid scenarios, and 10 worked scenarios |
| ODFI and RDFI perspectives | Outbound construction vs inbound parsing and reconciliation, separating interbank format, institution-specific customer formats and internal processing choices |
| Requirements Studio | Business and functional requirements, field specs, batching rules, validation rules, error scenarios, acceptance criteria, positive/negative/boundary tests, traceability |

## Website sections (target)

Overview · Guide (9 chapters) · Field reference · SEC codes · Batching · Return and NOC codes · Codes and values · Decoder · Entry builder · About · Full reference on one page.

## Disclaimer (applies to all content)

All content is a directional reference based on publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. It must be reviewed and approved by qualified Nacha experts (e.g., Accredited ACH Professionals, AAPs) and the institution's compliance owners before use. The author accepts no responsibility for any use, misuse, error or omission.

## Constraints and guardrails

- **The repository is the long-term source of truth,** not conversation history.
- **Never invent** a field position, length, value or rule. If something can't be verified, say so.
- **Label authority on every rule:** PUB (public Nacha) · FED (Federal Reserve) · REC (common practice) · ILL (illustrative) · UNV (unverified interpretation).
- **Public sources only.** Nothing from the licensed Nacha Operating Rules; original explanations of public material only.
- **Fully generic public content:** no employer names, confidential information, employer-specific implementation details or API keys. All banks, companies, routing and account numbers in examples are fictional unless labelled as public reference data.
- **One structured data model** for field definitions, shared by every page and the one-page edition. No separate hand-maintained copies.
- **Incremental change:** preserve existing features and knowledge; refactor rather than rewrite.
- **Out of scope:** plugins, Atlassian Forge apps, Confluence, any connected service.

## Primary sources

- Nacha ACH Guide for Developers: https://achdevguide.nacha.org/ (primary public reference; developer guidance, not a substitute for the full Operating Rules)
- Other nacha.org pages for specific topics
- Federal Reserve (frbservices.org) only for FedACH-specific operational points Nacha does not publish

See SOURCE_REGISTER.md.

## Current state (2026-11-29)

- Repo `ACH-file-reference`; site https://kapilbhagavatula.github.io/ACH-file-reference/ ; AI-readable page `reference.html`.
- Details in KNOWLEDGE_CATALOG.md; history in CHANGELOG.md.
