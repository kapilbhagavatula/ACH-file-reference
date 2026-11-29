# Open questions

Unresolved technical, Nacha-interpretation and product questions. Each has an owner type and what would close it. Last reviewed 2026-11-29. Questions that could only be closed with the licensed Operating Rules (Q1, Q2, Q3, Q6, Q7, Q10) are out of scope since v1.2.0: that content was removed rather than verified.

## Nacha and network interpretation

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

## Product decisions needed

| # | Question | Default if not decided |
| --- | --- | --- |
| P1 | ~~Rename the repo?~~ **Decided 2026-11-26: rename to `ACH-reference`.** | — |
| P2 | ~~Which ChatGPT workflow?~~ **Decided 2026-11-29: no plugin; ChatGPT reads `reference.html` on the website.** | — |
| P3 | Data format for the shared model: JSON (one file per record type) or a single JSON/CSV? | JSON per record type plus a generated CSV export |
| P4 | ~~Rules-licensed content?~~ **Decided 2026-11-29: removed; public sources only.** | — |
| P5 | Keep the learning content (modules, Q&A, quiz bank) as a "Learn" section in the new product, or archive it? | Keep as a Learn section; it's part of the portfolio value |
| P6 | Vendor marked and DOMPurify into the repo instead of loading from jsDelivr? | Vendor them in Phase 2 |
| P7 | ~~Who verifies RULES items?~~ **Decided 2026-11-26: no internal verification; all content is directional and must be approved by Nacha experts (AAPs). Items stay labelled.** | — |
