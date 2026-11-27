# 01 — ACH file structure

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

A Nacha ACH file is fixed-width ASCII text. Every line (a record) is exactly 94 characters, and position 1 is the record type code. Records appear in a fixed order; every header has a matching control record. (PUB, S01)

## Hierarchy

```
ACH File
 ├─ 1  File Header                     one per file
 ├─ Batch (one or more)
 │   ├─ 5  Company/Batch Header        one per batch
 │   ├─ 6  Entry Detail                one per payment
 │   │   └─ 7  Addenda                 0..n, directly after its entry
 │   └─ 8  Company/Batch Control       one per batch
 ├─ 9  File Control                    one per file
 └─ 9999…9999  padding                 0–9 lines to reach a multiple of 10
```

| Type | Record | Count | Job | Layout ID |
| --- | --- | --- | --- | --- |
| 1 | File Header | 1 per file | Who sent the file, to whom, when | FH |
| 5 | Company/Batch Header | 1 per batch | Originator, SEC code, purpose, intended settlement date | BH |
| 6 | Entry Detail | 1 per payment | Receiver's bank and account, amount, direction, trace | ED_PPD_CCD, ED_WEB_TEL, ED_CIE_MTE |
| 7 | Addenda | 0..n per entry, per SEC rules | Extra information for the entry before it | AD05, AD99, AD98 |
| 8 | Company/Batch Control | 1 per batch | Counts, hash, totals for the batch | BC |
| 9 | File Control | 1 per file | Counts, hash, totals for the file | FC |
| 9…9 | Padding | 0–9 | Fill the last block of 10 | PAD |

## Relationships

- **File ↔ batch:** a file holds any number of batches, from one or many Originators. The File Header addresses one hop (sender → next processor); it does not name the Originators or final banks. (PUB / REC)
- **Batch ↔ entry:** every entry inherits the batch's Originator, SEC code, description and effective date. Entries share a batch only when SEC code, Effective Entry Date, Company ID and Company Entry Description match (BAT-001). (PUB)
- **Entry ↔ addenda:** an addenda belongs to the entry directly above it (indicator in position 79, link in addenda 88–94). There is no batch-level addenda. (PUB)
- **Header ↔ control:** Batch Control repeats Service Class, Company ID, ODFI ID and Batch Number; File Control summarizes all batches. (PUB)

## Formatting rules

| Field type | Rule | Example |
| --- | --- | --- |
| Numeric | Unsigned, right-justified, zero-filled; no decimal point or sign | $25.00 in 10 positions → `0000002500` |
| Alphanumeric | Left-justified, space-filled | `ACME CORP` in 16 → `ACME CORP·······` |
| Codes | Uppercase only | `PPD`, `PAYROLL` |
| Account number | Alphanumeric: as issued by the RDFI, left-justified, spaces after; never zero-padded | `1234` → `1234` + 13 spaces |

Debit and credit always describe the **Receiver's** account (transaction code 22 = credit the Receiver's checking).

## Blocking and padding

The blocking factor is 10: the total record count, File Header and File Control included, must be a multiple of 10. Lines of 94 nines are added **after** the File Control. Padding is counted in Block Count but never in Entry/Addenda Count. (PUB)

## Life of a file (ODFI → RDFI)

```
Originator ──▶ ODFI ──file──▶ ACH Operator (FedACH / EPN) ──new files──▶ RDFI ──▶ Receiver
```

The ACH Operator reads every entry's RDFI (Entry Detail 4–12), sorts entries from all incoming files, and builds new outbound files per receiving bank, with itself as origin. (PUB / REC)
