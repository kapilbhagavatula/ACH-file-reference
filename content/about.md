# About this reference

ACH File Intelligence is an independent, field-level reference to the Nacha ACH file format, built for the people who design, build and test ACH file processing: product managers, analysts, engineers and QA.

## Disclaimer

This site is a **directional reference** compiled from **publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers**, plus a small number of public Federal Reserve documents for FedACH-specific points.

- It is not the Nacha Operating Rules, and it is not legal, compliance or Nacha-certified advice.
- Content that exists only in the licensed Nacha Operating Rules — such as return timeframes, dishonored-return layouts and field layouts for SEC codes other than PPD, CCD, WEB and CIE — is deliberately **not** reproduced here.
- Anything built on this material must be reviewed and approved by qualified Nacha experts — for example, Accredited ACH Professionals (AAPs) — and the institution's compliance owners before use.
- The author provides this material as-is and accepts no responsibility or liability for any use, misuse, error or omission.
- All banks, companies, people, routing and account numbers in examples are fictional.

## How to read the source tags

| Tag | Meaning |
| --- | --- |
| {PUB} | Official public Nacha guidance (Developer Guide, nacha.org) |
| {FED} | Federal Reserve public material, FedACH-specific |
| {GOV} | U.S. government public-domain material (Treasury Fiscal Service), used for the full transaction-code list |
| {REC} | Engineering recommendation or common practice, not a Nacha rule |
| {UNV} | Unverified interpretation |

## How the site is built

Every field definition, code list, rule and example lives once, as structured data in the repository's `data/` folder. The guide, the field reference, the decoder, the entry builder and the one-page reference all read from that same data, so they can't drift apart. Every sample record and batching scenario is generated and checked by code: 94 characters, valid check digits, reconciled counts, hashes and totals.

## Using this reference with AI tools

The whole reference is also published as a single plain page with no scripts — [Full reference on one page](reference.html) — so AI assistants such as ChatGPT, and anyone printing it, can read everything in one place. Point your assistant at that page's address.

## Sources

| Source | Used for |
| --- | --- |
| [Nacha ACH Guide for Developers — ACH File Overview](https://achdevguide.nacha.org/ach-file-overview) | Record order, formatting, blocking, transaction and service class codes, batching |
| [Nacha ACH Guide for Developers — ACH File Details](https://achdevguide.nacha.org/ach-file-details) | Record layouts, SEC code descriptions |
| [Nacha — Company Entry Descriptions](https://www.nacha.org/rules/risk-management-topics-company-entry-descriptions) | PAYROLL and PURCHASE |
| [Nacha — Micro-Entries](https://www.nacha.org/micro-entries) | ACCTVERIFY |
| [Nacha ISO 20022 Guide — ACH returns (camt.053)](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf) | Return and change code titles; return (99) and NOC (98) addenda layouts and how a return entry is built; CIE entry positions |
| [Nacha Request for Comment — IATs and Related Topics (March 2025)](https://www.nacha.org/system/files/2025-03/Proposed%20Modifications%20to%20the%20Rules_0.pdf) | Definitions of all 23 SEC codes |
| [U.S. Treasury, Bureau of the Fiscal Service — data registry, ACH_TransactionCode](https://www.fiscal.treasury.gov/data/FMSv48/PIRSRFv10/Library/AttributeDataDictionary.html) | Full transaction-code list (public domain) |
| [Bank of North Dakota — ACH overview](https://bnd.nd.gov/pdf/cashplus_ach_overview.pdf) | Cross-check of loan transaction codes 51–56 |
| [Nacha — IAT Specific Data Elements](https://www.nacha.org/system/files/2023-04/IAT-Specific-Data-Elements.pdf) | IAT addenda count |
| [Nacha — ACH Network Risk and Enforcement Topics](https://www.nacha.org/rules/ach-network-risk-and-enforcement-topics) | Return rate levels |
| [Federal Reserve — FedACH Processing Schedule](https://www.frbservices.org/resources/resource-centers/same-day-ach-resource-center/fedach-processing-schedule/) | Deadlines and settlement times |
| [Federal Reserve — FedACH SameDay Service](https://www.frbservices.org/financial-services/ach/same-day-service.html) | Same Day eligibility |
| [Federal Reserve — On-us Inclusion Interface Guide](https://www.frbservices.org/financial-services/ach/fedpayments-reporter/on-us-inclusion-interface-guide.html) | Immediate Destination and Origin at FedACH |
| [Nacha Operating Rules](https://www.nacha.org/rules) | Not used. The authoritative, licensed rules — consult them for anything this reference leaves out |
