# 05 — Batching scenarios

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. All records, names, routing and account numbers are fictional. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

Every record, count, total and hash below was generated and checked by `tools/gen_scenarios.py` using the shared field definitions. Rule IDs (BAT-, VR-) refer to `data/batching_rules.json` and `data/validation_rules.json`. Origin/destination in File Headers are sample values.

## Scenario 1 — One originator, one SEC code, one batch

**Situation:** ACME pays three employees on the same date.

**Grouping:** One batch: PPD · PAYROLL · Nov 27 · Company ID 1123456789.

**Why:** All four batch-key values (BAT-001) are the same, and every entry is a credit, so Service Class 220 fits (BAT-003).

**Fields involved:** BH 2–4 = 220; BH 51–53 = PPD; BH 54–63 = PAYROLL; BH 70–75 = 261127.

**Control-total implications:** Count 3, hash = 09100001 + 07300002 + 05300003, credits = $7,537.75, debits = 0.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 3 | 3 | 0021700006 | $0.00 | $7,537.75 |

File: 1 batch(es), 3 entry/addenda records, hash 0021700006, debits $0.00, credits $7,537.75, 10 lines = block count 1.

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
6320730000249988776655       0000198725EMP0057        JAMES OKAFOR            0123456780000002
6220530000311200345          0000310000EMP0101        LENA PARK               0123456780000003
822000000300217000060000000000000000007537751123456789                         123456780000001
9000001000001000000030021700006000000000000000000753775                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:** none — all lengths, check digits, counts, hashes, totals and padding reconcile.

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 2 — One originator, multiple SEC codes

**Situation:** ACME pays payroll (to consumers) and collects an invoice from a business customer on the same date.

**Grouping:** Two batches: PPD/PAYROLL and CCD/INVOICE.

**Why:** The SEC code differs (and so does the description), so they cannot share a batch (BAT-001, BAT-002). Same Originator, so both batches carry the same Company ID.

**Fields involved:** Batch 1 BH 51–53 = PPD; batch 2 BH 51–53 = CCD; batch 2 entry 79 = 1 with a 05 addenda.

**Control-total implications:** Batch 2 count = 2 (entry + addenda); file count = 4; file hash = sum of both batch hashes.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 2 | 2 | 0016400003 | $0.00 | $4,437.75 |
| 2 | ACME CORP | CCD | INVOICE | 261127 | 225 | 1 | 2 | 0004400004 | $12,500.00 | $0.00 |

File: 2 batch(es), 4 entry/addenda records, hash 0020800007, debits $12,500.00, credits $4,437.75, 10 lines = block count 1.

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
6320730000249988776655       0000198725EMP0057        JAMES OKAFOR            0123456780000002
822000000200164000030000000000000000004437751123456789                         123456780000001
5225ACME CORP                           1123456789CCDINVOICE         261127   1123456780000002
627044000040501234567        0001250000INV20261188    CONTOSO PARTS INC       1123456780000003
705RMR*IV*2026-1188**12500.00\                                                     00010000003
822500000200044000040000012500000000000000001123456789                         123456780000002
9000002000001000000040020800007000001250000000000443775                                       
```

**Validation findings:** none — all lengths, check digits, counts, hashes, totals and padding reconcile.

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 3 — One originator, different effective entry dates

**Situation:** ACME runs regular payroll for Nov 27 and an off-cycle bonus for Nov 30.

**Grouping:** Two batches, identical except BH 70–75.

**Why:** Effective Entry Date is part of the batch key (BAT-001). A bonus is still compensation, so both use PAYROLL.

**Fields involved:** Batch 1 BH 70–75 = 261127; batch 2 = 261130.

**Control-total implications:** Each batch reconciles independently; file totals add both.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 2 | 2 | 0016400003 | $0.00 | $4,437.75 |
| 2 | ACME CORP | PPD | PAYROLL | 261130 | 220 | 1 | 1 | 0005300003 | $0.00 | $500.00 |

File: 2 batch(es), 3 entry/addenda records, hash 0021700006, debits $0.00, credits $4,937.75, 10 lines = block count 1.

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
6320730000249988776655       0000198725EMP0057        JAMES OKAFOR            0123456780000002
822000000200164000030000000000000000004437751123456789                         123456780000001
5220ACME CORP                           1123456789PPDPAYROLL         261130   1123456780000002
6220530000311200345          0000050000EMP0101        LENA PARK               0123456780000003
822000000100053000030000000000000000000500001123456789                         123456780000002
9000002000001000000030021700006000000000000000000493775                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:** none — all lengths, check digits, counts, hashes, totals and padding reconcile.

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 4 — Multiple originators consolidated into one file

**Situation:** The ODFI sends one file holding batches for three customers.

**Grouping:** Three batches, one per Originator, one File Header and File Control.

**Why:** Company Identification is part of the batch key, so each Originator has its own batches (BAT-005). The File Header names the sending bank and destination, not the Originators.

**Fields involved:** Each BH 41–50 differs; BH 80–87 (ODFI) is the same; trace sequence continues across batches (BAT-010, common practice).

**Control-total implications:** Batch numbers 1–3; file batch count 3; file debits come only from CITY GAS, credits from the other two.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 1 | 1 | 0009100001 | $0.00 | $2,450.50 |
| 2 | NORTHWIND SUPPLY | CCD | VENDOR PAY | 261127 | 220 | 1 | 1 | 0006100005 | $0.00 | $875.00 |
| 3 | CITY GAS CO | PPD | GAS BILL | 261127 | 225 | 2 | 2 | 0016400003 | $233.69 | $0.00 |

File: 3 batch(es), 4 entry/addenda records, hash 0031600009, debits $233.69, credits $3,325.50, 20 lines = block count 2.

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
822000000100091000010000000000000000002450501123456789                         123456780000001
5220NORTHWIND SUPPLY                    1987654321CCDVENDOR PAY      261127   1123456780000002
6220610000523300441          0000087500PO77812        BRIGHT TOOLS LLC        0123456780000002
822000000100061000050000000000000000000875001987654321                         123456780000002
5225CITY GAS CO                         1555000111PPDGAS BILL        261127   1123456780000003
6270730000249988776655       0000013499ACCT55120      JAMES OKAFOR            0123456780000003
6270910000194433221100       0000009870ACCT55133      MARIA GARCIA            0123456780000004
822500000200164000030000000233690000000000001555000111                         123456780000003
9000003000002000000040031600009000000023369000000332550                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:** none — all lengths, check digits, counts, hashes, totals and padding reconcile.

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 5 — Mixed debit and credit entries

**Situation:** NORTHWIND settles with a trading partner: one credit and one debit on the same date, same description.

**Grouping:** One batch with Service Class 200 (mixed). Alternative: split into a 220 and a 225 batch if the ODFI prefers.

**Why:** Debit and credit share the batch key, so they may share a batch only under 200 (BAT-003). Splitting is an institution choice (BAT-004, REC).

**Fields involved:** BH 2–4 = 200; entry codes 22 and 27.

**Control-total implications:** Batch debits $150.00 and credits $400.00 are both non-zero.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | NORTHWIND SUPPLY | CCD | SETTLEMENT | 261127 | 200 | 2 | 2 | 0010500009 | $150.00 | $400.00 |

File: 1 batch(es), 2 entry/addenda records, hash 0010500009, debits $150.00, credits $400.00, 10 lines = block count 1.

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5200NORTHWIND SUPPLY                    1987654321CCDSETTLEMENT      261127   1123456780000001
6220610000523300441          0000040000SET1127        BRIGHT TOOLS LLC        0123456780000001
627044000040501234567        0000015000SET1127        CONTOSO PARTS INC       0123456780000002
820000000200105000090000000150000000000400001987654321                         123456780000001
9000001000001000000020010500009000000015000000000040000                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:** none — all lengths, check digits, counts, hashes, totals and padding reconcile.

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 6 — Separate batches for different company entry descriptions

**Situation:** ACME pays wages and reimburses employee expenses on the same date.

**Grouping:** Two batches: PAYROLL and EXP REIMB.

**Why:** The description is part of the batch key (BAT-001), and expense reimbursements are expressly excluded from PAYROLL (data/company_entry_descriptions.json).

**Fields involved:** BH 54–63 = PAYROLL vs EXP REIMB.

**Control-total implications:** The same employee appears in both batches; that's fine, each entry has its own trace number.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 1 | 1 | 0009100001 | $0.00 | $2,450.50 |
| 2 | ACME CORP | PPD | EXP REIMB | 261127 | 220 | 1 | 1 | 0009100001 | $0.00 | $123.45 |

File: 2 batch(es), 2 entry/addenda records, hash 0018200002, debits $0.00, credits $2,573.95, 10 lines = block count 1.

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
822000000100091000010000000000000000002450501123456789                         123456780000001
5220ACME CORP                           1123456789PPDEXP REIMB       261127   1123456780000002
6220910000194433221100       0000012345EMP0042        MARIA GARCIA            0123456780000002
822000000100091000010000000000000000000123451123456789                         123456780000002
9000002000001000000020018200002000000000000000000257395                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:** none — all lengths, check digits, counts, hashes, totals and padding reconcile.

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 7 — Batch totals that do not reconcile

**Situation:** A batch control states a credit total that doesn't match the entries.

**Grouping:** Same single batch as scenario 1 (2 entries).

**Why:** The Batch Control credit total was keyed as $4,437.00 instead of the computed $4,437.75.

**Fields involved:** BC 33–44 (Total Credit Entry Dollar Amount).

**Control-total implications:** Validation flags VR-012. Here the File Control was built from the actual entries, so a check that adds up the stated Batch Controls would also disagree with it. Typical outcome: the batch or file is rejected (institution policy).

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 2 | 2 | 0016400003 | $0.00 | $4,437.75 |

File: 1 batch(es), 2 entry/addenda records, hash 0016400003, debits $0.00, credits $4,437.75, 10 lines = block count 1. (Computed values; the file below deliberately states some differently.)

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
6320730000249988776655       0000198725EMP0057        JAMES OKAFOR            0123456780000002
822000000200164000030000000000000000004437001123456789                         123456780000001
9000001000001000000020016400003000000000000000000443775                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:**

- VR-012: Batch 1: total credits 000000443700 ≠ computed 000000443775

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 8 — File totals that do not reconcile

**Situation:** Every batch reconciles, but the File Control hash was copied from batch 1 only.

**Grouping:** Two valid batches.

**Why:** File Control hash must equal the sum of all batch hashes (BAT-009).

**Fields involved:** FC 22–31 (Entry Hash).

**Control-total implications:** Validation flags VR-015 on the File Control; typical outcome is file rejection.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 1 | 1 | 0009100001 | $0.00 | $2,450.50 |
| 2 | NORTHWIND SUPPLY | CCD | VENDOR PAY | 261127 | 220 | 1 | 1 | 0006100005 | $0.00 | $875.00 |

File: 2 batch(es), 2 entry/addenda records, hash 0015200006, debits $0.00, credits $3,325.50, 10 lines = block count 1. (Computed values; the file below deliberately states some differently.)

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
822000000100091000010000000000000000002450501123456789                         123456780000001
5220NORTHWIND SUPPLY                    1987654321CCDVENDOR PAY      261127   1123456780000002
6220610000523300441          0000087500PO77812        BRIGHT TOOLS LLC        0123456780000002
822000000100061000050000000000000000000875001987654321                         123456780000002
9000002000001000000020009100001000000000000000000332550                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:**

- VR-015: File Control: entry hash 0009100001 ≠ computed 0015200006

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 9 — Incorrect Service Class Code

**Situation:** A credits-only (220) batch accidentally contains a debit.

**Grouping:** Should be either 200, or two batches (220 for the credit, 225 for the debit).

**Why:** 220 allows only credit-side codes (BAT-003, VR-020). Also check the business purpose: debiting an employee under PAYROLL is unusual and may need its own description.

**Fields involved:** BH 2–4 and BC 2–4 = 220; entry 2 transaction code 27.

**Control-total implications:** Totals reconcile, so only the service-class check catches it.

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | PPD | PAYROLL | 261127 | 220 | 2 | 2 | 0016400003 | $50.00 | $2,450.50 |

File: 1 batch(es), 2 entry/addenda records, hash 0016400003, debits $50.00, credits $2,450.50, 10 lines = block count 1. (Computed values; the file below deliberately states some differently.)

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5220ACME CORP                           1123456789PPDPAYROLL         261127   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
6270730000249988776655       0000005000EMP0057        JAMES OKAFOR            0123456780000002
822000000200164000030000000050000000002450501123456789                         123456780000001
9000001000001000000020016400003000000005000000000245050                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:**

- VR-020: Line 4: debit code 27 in a 220 (credits-only) batch

*Authority: PUB (batch key, controls) + ILL (data).*

## Scenario 10 — Incorrect entry/addenda count and hash

**Situation:** The batch control was generated before an addenda and a late entry were added.

**Grouping:** One CCD batch with 2 entries and 1 addenda (count should be 3).

**Why:** Count must include type 7 records (BAT-008); hash must include every entry's RDFI ID.

**Fields involved:** BC 5–10 and BC 11–20.

**Control-total implications:** Validation flags VR-010 (count 000001 vs 000003) and VR-011 (hash missing the late entry).

| Batch | Company | SEC | Description | Eff. date | SCC | Entries | Count (6+7) | Hash | Debits | Credits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | ACME CORP | CCD | INVOICE | 261127 | 225 | 2 | 3 | 0010500009 | $12,720.00 | $0.00 |

File: 1 batch(es), 3 entry/addenda records, hash 0010500009, debits $12,720.00, credits $0.00, 10 lines = block count 1. (Computed values; the file below deliberately states some differently.)

```
101 12345678011234567892611250900A094101SAMPLE BANK            SAMPLE SENDER                  
5225ACME CORP                           1123456789CCDINVOICE         261127   1123456780000001
627044000040501234567        0001250000INV20261188    CONTOSO PARTS INC       1123456780000001
705RMR*IV*2026-1188**12500.00\                                                     00010000001
6270610000523300441          0000022000INV20261190    BRIGHT TOOLS LLC        0123456780000002
822500000100044000040000012720000000000000001123456789                         123456780000001
9000001000001000000030010500009000001272000000000000000                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

**Validation findings:**

- VR-010: Batch 1: entry/addenda count 000001 ≠ computed 000003
- VR-011: Batch 1: entry hash 0004400004 ≠ computed 0010500009

*Authority: PUB (batch key, controls) + ILL (data).*
