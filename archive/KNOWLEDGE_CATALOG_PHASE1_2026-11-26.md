# Knowledge catalog

Inventory of everything the project holds as of 2026-11-26 (Phase 1 audit). Nothing here has been removed or changed; this file records what exists, where, and how trustworthy it is.

**Audit method and limit.** The live site (https://kapilbhagavatula.github.io/ACH-reference-/) was checked and matches the four files delivered on 2026-11-25. The GitHub repository itself could not be opened directly from this session, so any file added to the repo by other means is not listed here. Re-run this inventory against the repo's file list before Phase 2.

**Status key**

| Code | Meaning |
| --- | --- |
| `PUB` | Official public Nacha guidance (Developer Guide or nacha.org page) |
| `RULES` | From the licensed Nacha Operating Rules; needs verification by someone with authorized access |
| `FED` | Federal Reserve public material (FedACH-specific) |
| `REC` | Engineering recommendation or common practice, not a Nacha rule |
| `ILL` | Illustrative example (fictional data) |
| `UNV` | Unverified interpretation |

Verification note: content tagged `PUB` was drafted from Nacha pages fetched on 2026-11-24/25, but no field-by-field re-check against the live Developer Guide has been done yet. That is a Phase 7 task; until then treat `PUB` as "sourced, pending re-verification".

## 1. Assets

| Asset | Location | What it holds | Status |
| --- | --- | --- | --- |
| `index.html` | Repo root (live) | Page shell, search, contents nav, Record Decoder, Entry Builder, embedded layout data for 12 record layouts | Live |
| `nacha-reference.md` | Repo root (live) | All reference prose: 8 modules, 25 Q&As, 2 self-check results, sources | Live, single prose source |
| `README.md` | Repo root | GitHub Pages and custom GPT setup, update workflow | Live |
| `gpt-instructions.md` | Repo root | Instructions for an interim ChatGPT custom GPT | Live; to be superseded by the Plugin Build Pack |
| Master notes doc | Claude Docs (private) | Same content as `nacha-reference.md`, as authored during teaching | Superseded by the repo file |
| Course v1 page | Claude artifact (private) | First interactive course: decoder, entry builder, 49 quiz questions, earlier layouts | Superseded; quiz bank archived in `archive/QUIZ_BANK_V1.md` |
| `archive/QUIZ_BANK_V1.md` | Repo (new) | 49 questions with answers and explanations from course v1 | Archived |

## 2. Features (index.html)

| Feature | Behaviour today |
| --- | --- |
| Reference rendering | Fetches `nacha-reference.md` at load, renders Markdown (marked 12.0.2), sanitizes HTML (DOMPurify 3.1.6) |
| Contents nav | Built from `##`/`###` headings; sticky on desktop, horizontal row on mobile; highlights the current section |
| Search | Press `/`; matches all terms across headings, paragraphs, list items, table rows and code blocks; up to 40 results with section path; hyphen/en-dash tolerant (`55-76` finds `55–76`) |
| Record Decoder | Paste one record or a whole file; colours by record type; tracks the batch SEC code to choose PPD/CCD, WEB/TEL or CIE/MTE entry layout; distinguishes 05, 98, 99 addenda; click or keyboard-select a field for name, positions, length, type, value and meaning |
| Decoder validation | See section 6 |
| Entry Builder | PPD, CCD, WEB, CIE entries from form inputs (8 transaction codes); live 94-character record; field explanations; copy; send to decoder |
| Decode buttons | Any code block containing 94-character records gets a "Decode" button |
| Local preview fallback | If the `.md` can't be fetched (opened from disk), offers a file picker |
| Default decoder sample | A generated 10-line PPD file (1 batch, 1 entry, 5 padding lines) |

## 3. Data definitions

| Layout | Fields | Defined in `index.html` | Also tabled in `nacha-reference.md` | Status |
| --- | --- | --- | --- | --- |
| File Header (1) | 13 | Yes | Module 2 | `PUB` |
| Company/Batch Header (5) | 13 | Yes | Module 3 | `PUB` |
| Entry Detail PPD/CCD (6) | 11 | Yes | Module 4 | `PUB` |
| Entry Detail WEB/TEL (6) | 11 | Yes (derived from PPD) | Module 5 | `PUB` (WEB); TEL note "single may be blank" is `UNV` |
| Entry Detail CIE/MTE (6) | 11 | Yes (derived from PPD) | Module 5 | `PUB` for CIE swap; MTE sharing it is `RULES` |
| Addenda 05 (7) | 5 | Yes | Module 6 | `PUB` |
| Return addenda 99 (7) | 8 | Yes | Module 6 | `RULES` |
| NOC addenda 98 (7) | 9 | Yes | Module 6 | `RULES` |
| Batch Control (8) | 11 | Yes | Module 7 | `PUB` |
| File Control (9) | 8 | Yes | Module 7 | `PUB` |
| Padding | 1 | Yes | Modules 1, 7 | `PUB` |
| CTX entry, IAT batch/entry, POS/SHR/MTE 02 addenda, check-conversion entries | — | No | Module 8 (descriptive only) | `RULES` (IAT addenda count 7–12 is `PUB`) |

Automated checks run 2026-11-26: all 12 `index.html` layouts are contiguous 1–94 with no gaps or overlaps; all 88 position rows in the Markdown tables have lengths that match their ranges.

Reference tables also in the Markdown: transaction codes (checking, savings, GL, loan; `RULES` beyond the 8 codes on the Developer Guide page), Service Class Codes 200/220/225 (`PUB`), required Company Entry Descriptions (`PUB`), addenda type codes 02/05/10–18/98/99 (`RULES`), 8 return codes with windows (`RULES`), NOC change codes C01/C02/C03/C05 (`RULES`).

## 4. Reference content by module

| Module | Topics | Q&As | Main statuses |
| --- | --- | --- | --- |
| How to use | Position convention, formatting summary, update instructions | — | `REC` |
| 1 Foundations | Five participants, record types and order, formatting, blocking | 1 (padding rules) | `PUB`; tape-era origin of blocking is `UNV` |
| 2 File Header | Layout, decoded sample, common mistakes | 4 (origin/destination for a high-volume bank; Fed routing number; 7 sample headers; name padding; Reference Code); key-point note on Fed routing | `PUB`, `FED`, `ILL`; File ID Modifier 36/day is derived `REC` |
| 3 Batch Header | Layout, sample, batching rule, required descriptions, effective vs settlement date | 8 (Company Name for consumers; Discretionary Data; Company ID per account; one customer many payments; description vs addenda; Originator Status Code; trace uniqueness ×2) | `PUB`, `RULES` (status codes 0/2), `REC` |
| 4 Entry Detail | Layout, sample, transaction codes, check digit, trace numbers, prenotes | 2 (account number justification; 4-digit account) | `PUB`, `RULES`, `ILL` |
| 5 PPD/CCD/WEB/CIE | Comparison matrix, each code in depth, WEB and CIE layouts and samples | 4 (WEB vs CIE; CIE scope; consumer pays business outside bill pay; debit/credit perspective) | `PUB`, `RULES`; consumer-to-business outside bill pay is `UNV` |
| 6 Addenda, returns, NOCs | 05 layout, addenda type codes, return and NOC layouts/samples, return and change codes | 5 (record 7 belongs to record 6; addenda type code; how banks send returns/NOCs; worked R03 return; batching returns) | `RULES`, `REC`, `ILL` |
| 7 Controls | Batch and File Control layouts, decoded samples, entry hash, counting rules, balanced vs unbalanced | 1 (padding after File Control); self-check 4/7 | `PUB`, `ILL` |
| 8 Other SEC codes | CTX, IAT, POS/SHR/MTE, check conversion, TEL, ENR/DNE, COR, ADV, ACK/ATX, TRC/TRX | — ; self-check 4/7 | `RULES`, partly `PUB` |
| Sources | Source list and caveats | — | — |

## 5. Examples (all fictional unless noted)

| Example | Where | Verified 94 chars |
| --- | --- | --- |
| Full sample file: PPD (2 credits + addenda), CCD (debit + addenda), WEB (debit), 20 lines | Course v1 page; control records reused in Module 7 | Yes |
| Default decoder file (10 lines) | `index.html` | Yes |
| File Header, Digital First Bank × 7 files (placeholder Fed routing `FFFFFFFFF`) | Module 2 | Yes |
| Batch Header PPD/PAYROLL | Module 3 | Yes |
| Entry Detail PPD; 4-digit account variant | Module 4 | Yes |
| WEB debit; CIE batch header + entry | Module 5 | Yes |
| 05 addenda; R01 return; C01 NOC; R03 return with copied batch header | Module 6 | Yes |
| Batch Control, File Control | Module 7 | Yes |
| FRB Atlanta 0610-0014-6 (Check 21 destination, not ACH) | Module 2 Q&A | `FED` public data |

Example routing numbers used: 123456780, 091000019, 073000024, 053000031 (course v1 sample file), 044000040, 061000052 — all chosen to pass the check digit; any resemblance to real institutions is unintended and should be checked in Phase 7.

## 6. Validation rules implemented (decoder and builder)

1. Every line is exactly 94 characters.
2. Routing check digit (weights 3-7-1-3-7-1-3-7) on every entry.
3. Entry trace number starts with the batch's ODFI ID (skipped for return transaction codes).
4. Addenda indicator agrees with whether an addenda follows (both directions).
5. Batch Control: entry/addenda count, entry hash (rightmost 10), total debits, total credits, Service Class Code, Company ID and Batch Number against the header.
6. File Control: batch count, block count, entry/addenda count, hash, totals.
7. Total lines a multiple of 10; only all-9 padding after the File Control.
8. Builder: routing length and check digit; CIE credit-only; WEB credit only P2P (warning); prenotes zero, live entries non-zero; CIE name ≤15, ID ≤15 for non-CIE; 15-digit trace.

Not yet validated: record sequence (e.g. 6 before any 5), File Header constants, date formats, Service Class vs actual debit/credit mix, SEC-code vs transaction-code applicability, addenda type allowed per SEC code, numeric-field content.

## 7. Duplicates, conflicts, gaps and unverified items

| # | Type | Finding | Proposed handling |
| --- | --- | --- | --- |
| 1 | Duplicate | Field layouts exist in three places: `index.html` arrays, `nacha-reference.md` tables, and the archived course v1 page | Phase 2: one structured data file generates both UI and tables |
| 2 | Conflict (resolved in text) | Module 2 lists the Fed's five duplicate-file criteria, then a later Q&A says the modernized platform added debit/credit totals and dropped one | Consolidate into one statement; record the dropped criterion as an open question |
| 3 | Unverified | Decoder note "TEL single may be blank" for Payment Type Code | Verify or remove |
| 4 | Unverified | Payment Type Code may carry Originator-defined codes since Sept 17, 2021 (paraphrased from a developer-guide summary) | Re-verify wording on the live Developer Guide |
| 5 | Licensed | Originator Status Code values 0 and 2; return/NOC layouts; return windows; dishonored-return and refused-NOC codes; CTX and IAT field positions; transaction codes beyond the 8 on the Developer Guide | Mark `RULES`; verify with authorized Rules access |
| 6 | Interpretation | Consumer paying a business outside bill pay → likely CIE | Keep as `UNV`; open question |
| 7 | Gap | No complete SEC-code matrix (status, applicability, transaction codes, addenda rules for every code) | Phase 2–3 |
| 8 | Gap | Only 2 of 10 brief batching scenarios exist in worked form | Phase 3 |
| 9 | Gap | No ODFI/RDFI perspective pages beyond the returns Q&A | Phase 3 |
| 10 | Gap | No per-field permitted values, dependencies, example, source location or last-verified date | Phase 2 data model |
| 11 | Gap | No automated test suite in the repo | Phase 2 |
| 12 | Gap | Quiz results for modules 1–6 were not recorded | None needed; quiz bank archived |
| 13 | Naming | Brief cites `/ACH-reference/`; the live repo is `ACH-reference-` | Decide whether to rename the repo (changes the URL) |
| 14 | Dependency | Page depends on jsDelivr (marked, DOMPurify) and Google Fonts | Consider vendoring the two libraries in Phase 2 |
