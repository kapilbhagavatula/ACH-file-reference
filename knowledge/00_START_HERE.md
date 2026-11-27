# ACH File Intelligence — knowledge pack

*Understand. Structure. Batch. Validate. Specify.*

## Disclaimer — read first

This material is a **directional reference** compiled from **publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers** (https://achdevguide.nacha.org/), plus a small number of public Federal Reserve documents for FedACH-specific points.

- It is **not** the Nacha Operating Rules, and it is not legal, compliance or Nacha-certified advice.
- Items labelled **RULES** come from the licensed Nacha Operating Rules and have **not** been verified against an authorized copy.
- All requirements, designs and decisions based on this material **must be reviewed and approved by qualified Nacha experts** (for example, **Accredited ACH Professionals — AAPs**) and the institution's compliance owners before use.
- The author provides this material as-is and **accepts no responsibility or liability** for any use, misuse, error or omission. Users are solely responsible for verifying accuracy and suitability.
- All banks, companies, people, routing and account numbers in examples are **fictional**.

## Authority labels used everywhere

| Label | Meaning |
| --- | --- |
| PUB | Official public Nacha guidance (Developer Guide, nacha.org) — sourced, pending periodic re-check |
| RULES | Licensed Nacha Operating Rules — needs authorized verification |
| FED | Federal Reserve public material (FedACH-specific) |
| REC | Engineering recommendation / common practice — not a Nacha rule |
| ILL | Illustrative example (fictional data) |
| UNV | Unverified interpretation |
| Institution | Policy each bank decides for itself |

## Contents

| File | What it covers |
| --- | --- |
| 01_file_structure.md | Records 1/5/6/7/8/9, hierarchy, formatting, blocking, file flow |
| 02_record_layouts.md | Every field of every modeled record with stable IDs (`FH-03`, `BH-07`, `ED_WEB_TEL-09`…) |
| 03_sec_code_matrix.md | 23 SEC codes; detailed PPD/CCD/WEB/CIE differences; how to choose |
| 04_codes_and_values.md | Transaction codes, Service Class Codes, required descriptions, addenda types, return and NOC codes |
| 05_batching_scenarios.md | 10 worked batching scenarios with computed controls and validation findings |
| 06_rules_and_controls.md | Batching rules `BAT-###`, validation rules `VR-###`, control calculations |
| 07_odfi_rdfi_perspectives.md | Outbound vs inbound workflows; interbank vs customer vs internal layers |
| 08_requirements_studio.md | Requirement, AC and test templates; worked outbound batching example |
| 09_learning_reference.md | Original 8-module course content and 25 practitioner Q&As |
| 10_sources_and_limitations.md | Source register, verification status, open questions |
| data/*.json | Machine-readable source of truth for fields, SEC codes, codes and rules |

## Conventions

- Positions are 1-based and inclusive; every record is 94 characters.
- Debit/credit describe the Receiver's account.
- Numeric fields: right-justified, zero-filled. Alphanumeric: left-justified, space-filled.
