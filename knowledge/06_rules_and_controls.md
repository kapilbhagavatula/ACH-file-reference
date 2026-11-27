# 06 — Batching and validation rules

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

Authority codes: PUB = official public Nacha guidance · RULES = licensed Nacha Operating Rules, needs authorized verification · FED = Federal Reserve public material · REC = engineering recommendation · ILL = illustrative · UNV = unverified.

Use these IDs for traceability in requirements and test cases. The 'typical outcome' column is an engineering recommendation; actual handling is institution policy.

## Batching rules

| ID | Rule | Statement | Authority | Source |
| --- | --- | --- | --- | --- |
| BAT-001 | Batch key | Entries may share a batch only when SEC code, Effective Entry Date, Company Identification and Company Entry Description are all the same; any difference starts a new batch. | PUB | S01 |
| BAT-002 | One SEC code per batch | A batch carries exactly one SEC code (Batch Header 51–53). | PUB | S02 |
| BAT-003 | Service Class Code | 220 batches contain only credit-side transaction codes; 225 only debit-side; 200 may mix. | PUB | S01 |
| BAT-004 | Mixed entries | Debits and credits for the same batch key may share one 200 batch, or be split into 220 and 225 batches; which is preferred is an ODFI/institution choice. | REC |  |
| BAT-005 | Multiple originators | Each Originator (Company Identification) gets its own batches; one file can contain batches from many Originators. | PUB | S01 |
| BAT-006 | Batch numbering | Batch Number ascends within the file and is repeated in the Batch Control. | PUB | S02 |
| BAT-007 | Header/control match | Batch Control repeats Service Class Code, Company Identification, Originating DFI Identification and Batch Number from its header. | PUB | S02 |
| BAT-008 | Batch counts and totals | Batch Control Entry/Addenda Count = type 6 + type 7 records; Entry Hash = Σ RDFI IDs (4–11) mod 10^10; debit and credit totals in cents by transaction-code side. | PUB | S02 |
| BAT-009 | File totals | File Control: batch count, block count (all lines ÷ 10), entry/addenda count, hash = Σ batch hashes mod 10^10, debit and credit totals. | PUB | S02 |
| BAT-010 | Trace numbers | Trace = ODFI 8-digit ID (Batch Header 80–87) + 7-digit sequence; unique and ascending within the batch. Continuing the sequence across batches and the day is common practice (REC); exact uniqueness scope is OPEN Q7. | PUB | S02 |
| BAT-011 | Blocking | Total records (incl. File Header and File Control) padded with all-9 records after the File Control to a multiple of 10. | PUB | S01 |
| BAT-012 | Same Day ACH | Effective Entry Date of today, submitted before the ODFI's same-day cutoff, makes entries Same Day; $1,000,000 per-entry limit; IAT not eligible. | PUB | S01 |
| BAT-013 | Balanced files | A balanced file includes the offsetting entry to the Originator's own account so debits equal credits; unbalanced files leave the offset to the ODFI. ODFI decides which it accepts. | REC |  |
| BAT-014 | Returns batching | A return batch copies the original batch header (Company Name, Company ID, SEC code, description); returns from the same original batch may share one return batch; never mixed with forward entries. | REC |  |
| BAT-015 | Addenda placement | An addenda immediately follows its entry, belongs to that entry only, and repeats the entry trace sequence in 88–94. | PUB | S02 |

## Validation rules

| ID | Check | Statement | Authority | Typical outcome |
| --- | --- | --- | --- | --- |
| VR-001 | Record length | Every record is exactly 94 characters. | PUB | Reject file |
| VR-002 | Record sequence | Order: 1, then one or more (5, 6/7…, 8) batches, then 9, then padding. A 6/7 outside a batch, a 5 without its 8, or a second 1 is invalid. | PUB | Reject file |
| VR-003 | File Header constants | Priority 01, Record Size 094, Blocking Factor 10, Format Code 1. | PUB | Reject file |
| VR-004 | Routing check digit | Weights 3,7,1,3,7,1,3,7 on RDFI ID digits; check digit = (10 − sum mod 10) mod 10. | PUB | Reject entry/batch (institution policy) |
| VR-005 | Numeric fields | Numeric fields contain digits only, right-justified, zero-filled. | PUB | Reject |
| VR-006 | Trace prefix | Entry trace begins with the batch Originating DFI Identification (forward entries). | PUB | Reject batch |
| VR-007 | Addenda indicator | Indicator 1 ⇔ an addenda record follows the entry. | PUB | Reject batch |
| VR-008 | Addenda count limits | PPD/CCD/WEB/CIE: max one 05 addenda; TEL: none; CTX: up to 9,999; IAT: 7–12. | PUB | Reject batch |
| VR-009 | Addenda sequence link | Addenda 88–94 = last 7 digits of the entry trace. | PUB | Reject batch |
| VR-010 | Batch count | Batch Control Entry/Addenda Count = actual type 6 + 7 records. | PUB | Reject batch |
| VR-011 | Batch hash | Batch Control Entry Hash = Σ RDFI IDs mod 10^10. | PUB | Reject batch |
| VR-012 | Batch totals | Batch Control debit and credit totals = sums by transaction-code side. | PUB | Reject batch |
| VR-013 | Header/control match | Service Class, Company ID, ODFI ID, Batch Number equal between 5 and 8. | PUB | Reject batch |
| VR-014 | File counts | File Control batch count, entry/addenda count equal actual counts. | PUB | Reject file |
| VR-015 | File hash and totals | File Control hash and totals equal sums of batch values. | PUB | Reject file |
| VR-016 | Block count | Block Count = total lines incl. padding ÷ 10; total lines multiple of 10. | PUB | Reject file |
| VR-017 | Padding | Only all-9 records after the File Control. | PUB | Reject file |
| VR-018 | SEC-specific layout | Entry fields interpreted per SEC code (WEB 77–78 Payment Type Code; CIE name/ID swap). | PUB | Reject entry |
| VR-019 | CIE credit-only | CIE entries use credit transaction codes only. | PUB | Reject entry |
| VR-020 | Service class consistency | 220 has no debit-side codes; 225 has no credit-side codes. | PUB | Reject batch |
| VR-021 | Prenote amount | Prenote transaction codes carry zero amount. | PUB | Reject entry |
| VR-022 | Required descriptions | PAYROLL / PURCHASE etc. used where required (ODFIs not required to verify; institution may monitor). | PUB | Institution policy |
| VR-023 | Same Day limit | Same Day entries ≤ $1,000,000 each; no IAT. | PUB | Reject/move to next day (institution policy) |
| VR-024 | Duplicate file | Origin, destination, creation date/time, File ID Modifier (and at FedACH, totals) identify duplicates. | FED | Reject file |

## Control calculations

- **Entry/Addenda Count** = number of type 6 + type 7 records (batch: in the batch; file: in the file). Never headers, controls or padding.
- **Entry Hash** = Σ of the 8-digit Receiving DFI Identification (Entry Detail 4–11) of every type 6 record; keep the rightmost 10 digits. File hash = Σ batch hashes, rightmost 10. Addenda excluded.
- **Total Debit / Credit** = Σ amounts (cents) by transaction-code side (2nd digit 5–9 debit, 1–4 credit). Prenotes add 0.
- **Block Count** = total lines including padding ÷ 10. Padding = all-9 records after the File Control to reach a multiple of 10.
- **Worked example:** RDFI IDs 09100001 + 09100001 + 02100002 = 20300004 → hash `0020300004`. A 12-digit sum 123456789012 → `3456789012`.

