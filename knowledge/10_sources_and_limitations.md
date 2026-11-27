# 10 — Sources and limitations

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

Every source the project relies on, what it is trusted for, and how far it has been checked. Last reviewed 2026-11-26.

**Authority levels:** `PUB` official public Nacha guidance · `RULES` licensed Nacha Operating Rules (not openly published; needs authorized verification) · `FED` Federal Reserve public material · `REC` engineering recommendation · `ILL` illustrative · `UNV` unverified interpretation.

**Verification status:** *Drafted from source* = content written from a fetch of the page during the course (2026-11-24/25) · *Pending re-check* = needs a field-by-field comparison against the live page (Phase 7) · *Not openly available* = cannot be checked from public material.

| ID | Source | URL | Authority | Used for | Status | Last checked |
| --- | --- | --- | --- | --- | --- | --- |
| S01 | Nacha ACH Guide for Developers — ACH File Overview | https://achdevguide.nacha.org/ach-file-overview | `PUB` | 94-character fixed-width records; record order; numeric/alphanumeric/code formatting; blocking; transaction codes 22/23/27/28/32/33/37/38; batching rule (SEC code, effective date, Company ID, description); batch and file hash totals exist | Drafted from source; pending re-check | 2026-11-24 |
| S02 | Nacha ACH Guide for Developers — ACH File Details | https://achdevguide.nacha.org/ach-file-details | `PUB` | File Header, Batch Header (all but IAT), PPD/CCD and WEB/TEL entry layouts, 05 addenda, Batch and File Control layouts; SEC code descriptions incl. CIE; WEB P2P name requirement; Payment Type Code note; TXP convention | Drafted from source; pending re-check | 2026-11-24 |
| S03 | Nacha — Risk Management Topics: Company Entry Descriptions | https://www.nacha.org/rules/risk-management-topics-company-entry-descriptions | `PUB` | PAYROLL and PURCHASE scope and effective date (March 20, 2026); ODFI/RDFI obligations around them | Drafted from source; pending re-check | 2026-11-24 |
| S04 | Nacha — Micro-Entries | https://www.nacha.org/micro-entries | `PUB` | ACCTVERIFY description | Cited; pending re-check | 2026-11-24 |
| S05 | Nacha — ACH Risk Management 2023 proposed rule text (Appendix Three excerpts) | https://www.nacha.org/system/files/2023-05/ACH%20Risk%20Management%202023%20-%20Proposed%20Modifications%20to%20the%20Rules%20-%20May%202%202023.pdf | `PUB` (proposal text) | Company Entry Description examples and required words | Search excerpt only; pending re-check | 2026-11-24 |
| S06 | Nacha ISO 20022 mapping guide (camt.053 returns) | https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf | `PUB` | CIE/MTE name and ID positions; entry hash | Cited; pending re-check | 2026-11-24 |
| S07 | Nacha — IAT Specific Data Elements | https://www.nacha.org/system/files/2023-04/IAT-Specific-Data-Elements.pdf | `PUB` | IAT 7–12 addenda per entry | Cited; pending re-check | 2026-11-24 |
| S08 | Nacha Operating Rules (Appendix Three, Appendix Four) | Licensed; https://www.nacha.org/rules | `RULES` | Return and NOC addenda layouts; return and change codes; dishonored-return and refused-NOC codes; Originator Status Code values; CTX, IAT, check-conversion and card-entry layouts; transaction codes beyond the eight on S01 | Not openly available | — |
| S09 | Federal Reserve — On-us Inclusion Interface Guide | https://www.frbservices.org/financial-services/ach/fedpayments-reporter/on-us-inclusion-interface-guide.html | `FED` | Immediate Destination = ABA of a Federal Reserve Bank; Immediate Origin = sending DFI | Fetched | 2026-11-25 |
| S10 | Federal Reserve — FedACH Platform Modernization webinar (Oct 26, 2020) | https://www.frbservices.org/wp-content/uploads/fedach-platform-modernization-webinar.pdf | `FED` | Duplicate-file detection criteria (five legacy criteria; debit and credit totals added; one dropped) | Search excerpt only; dropped criterion not identified | 2026-11-25 |
| S11 | Federal Reserve — FedACH Participation Agreement Instructions | https://frbservices.org/binaries/content/assets/crsocms/forms/ach/agree-instructions-revised.pdf | `FED` | Alternate Access arrangement for Immediate Origin | Search excerpt only | 2026-11-25 |
| S12 | Federal Reserve — Check 21 Special Sort Options Guide | https://www.frbservices.org/wp-content/uploads/check21-special-sort-options-guide.pdf | `FED` | FRB Atlanta routing number as a Check 21 (not ACH) destination example | Search excerpt only | 2026-11-25 |

## Known limitations

- The full Operating Rules are licensed; anything tagged `RULES` must be confirmed by someone with authorized access before it is presented as definitive.
- The Developer Guide is developer-oriented and does not replace the Rules.
- Several sources (S05, S10–S12) were used from search excerpts, not full reads.
- No source gives a single public FedACH destination routing number; it comes from each bank's FedACH setup.

## Re-verification workflow (to adopt in Phase 2)

1. Each field and rule in the data model carries a `source_id` from this register, a `source_location` (page section), an `authority` and a `last_verified` date.
2. When a source page changes or a year passes, re-check every item citing it and update `last_verified`.
3. Anything that fails re-check moves to OPEN_QUESTIONS.md until resolved.

## Unverified and open items


| # | Question | Why it matters | Closes when | Owner |
| --- | --- | --- | --- | --- |
| Q1 | Exact Originator Status Code values beyond `1` (we have `0` for ADV, `2` for federal agencies) | Shown in Module 3 and the decoder | Checked against Rules Appendix Three | Rules access |
| Q2 | Return and NOC addenda field positions, return windows, dishonored (R61, R67–R70) and refused-NOC (C61–C69) codes | Module 6 tables and decoder layouts | Checked against Rules Appendices Three and Four | Rules access |
| Q3 | CTX entry positions 55–58 and 59–74; IAT batch and entry layouts; POP split of 40–54; 02 addenda layout | Needed for the SEC Code Explorer | Checked against Rules Appendix Three | Rules access |
| Q4 | Does a TEL single entry use `S` or may Payment Type Code be blank? | Decoder note currently says "may be blank" | Developer Guide or Rules confirms | Public source |
| Q5 | Exact wording of the 2021 change allowing Originator-defined Payment Type Codes, and which entries it applies to | Module 5 WEB text | Live Developer Guide re-check | Public source |
| Q6 | A consumer pays a business outside bill pay: CIE, or something else? | Module 5 Q&A labels it "most likely CIE" | Rules definition confirmed by compliance | Rules access |
| Q7 | Scope of trace-number uniqueness required by the Rules (per batch, file, day?) | Module 3 Q&A and future validation rule | Rules confirms | Rules access |
| Q8 | Which duplicate-detection criterion the modernized FedACH platform dropped | Module 2 Q&A has an incomplete statement | Full Fed document read | Fed source |
| Q9 | Is "blocking from tape-era 940-byte blocks" historically accurate? | Module 1 background note | Historical source found, or note removed | Public source |
| Q10 | Full transaction-code list and SEC-code applicability (which codes each SEC code allows) | SEC Code Explorer and validation | Rules confirms | Rules access |
| Q11 | Do any example routing numbers (091000019, 044000040, 061000052, 123456780…) belong to real institutions? | Examples must be clearly fictional | Checked against a public routing directory, or switched to reserved/obviously fake values | Maintainer |

