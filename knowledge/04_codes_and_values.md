# 04 — Codes and values

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

Authority codes: PUB = official public Nacha guidance · RULES = licensed Nacha Operating Rules, needs authorized verification · FED = Federal Reserve public material · REC = engineering recommendation · ILL = illustrative · UNV = unverified.

## Transaction codes (Entry Detail 2–3)

First digit = account type; second digit 1–4 credit side, 5–9 debit side. Debit/credit describe the Receiver account.

| Code | Account | Meaning | Side | Authority |
| --- | --- | --- | --- | --- |
| 21 | Checking | Return or NOC on a credit | credit | RULES |
| 22 | Checking | Credit (live) | credit | PUB |
| 23 | Checking | Prenote, credit | credit | PUB |
| 24 | Checking | Zero-dollar credit with remittance | credit | RULES |
| 26 | Checking | Return or NOC on a debit | debit | RULES |
| 27 | Checking | Debit (live) | debit | PUB |
| 28 | Checking | Prenote, debit | debit | PUB |
| 29 | Checking | Zero-dollar debit with remittance | debit | RULES |
| 31 | Savings | Return or NOC on a credit | credit | RULES |
| 32 | Savings | Credit (live) | credit | PUB |
| 33 | Savings | Prenote, credit | credit | PUB |
| 34 | Savings | Zero-dollar credit with remittance | credit | RULES |
| 36 | Savings | Return or NOC on a debit | debit | RULES |
| 37 | Savings | Debit (live) | debit | PUB |
| 38 | Savings | Prenote, debit | debit | PUB |
| 39 | Savings | Zero-dollar debit with remittance | debit | RULES |
| 41 | General ledger | Return or NOC on a credit | credit | RULES |
| 42 | General ledger | Credit (live) | credit | RULES |
| 43 | General ledger | Prenote, credit | credit | RULES |
| 44 | General ledger | Zero-dollar credit with remittance | credit | RULES |
| 46 | General ledger | Return or NOC on a debit | debit | RULES |
| 47 | General ledger | Debit (live) | debit | RULES |
| 48 | General ledger | Prenote, debit | debit | RULES |
| 49 | General ledger | Zero-dollar debit with remittance | debit | RULES |
| 51 | Loan | Return or NOC on a credit | credit | RULES |
| 52 | Loan | Credit (live) | credit | RULES |
| 53 | Loan | Prenote, credit | credit | RULES |
| 54 | Loan | Zero-dollar credit with remittance | credit | RULES |
| 55 | Loan | Loan debit (reversals only) | debit | RULES |
| 56 | Loan | Return or NOC on a debit | debit | RULES |

## Service Class Codes (Batch Header 2–4, Batch Control 2–4)

| Code | Meaning | Authority |
| --- | --- | --- |
| 200 | Mixed debits and credits | PUB |
| 220 | Credits only | PUB |
| 225 | Debits only | PUB |

## Required Company Entry Descriptions (Batch Header 54–63)

| Value | Required when | Not for | Effective | Authority |
| --- | --- | --- | --- | --- |
| PAYROLL | PPD credits for wages, salaries and similar compensation (tips, bonuses, commissions, payroll allotments e.g. HSA/IRA); leftmost 7 characters, last 3 optional | Pensions, expense reimbursements, tax refunds, dividends, vendor payments | 2026-03-20 | PUB |
| PURCHASE | Consumer debits (usually WEB) for online purchases of physical goods, incl. recurring goods first authorized online and BNPL installments | Services, rent, utilities, insurance, memberships | 2026-03-20 | PUB |
| ACCTVERIFY | Batches of Micro-Entries for account validation |  |  | PUB |
| REVERSAL | Batches of reversing entries |  |  | PUB |
| HCCLAIMPMT | CCD Health Care EFT Transactions |  |  | PUB |
| AUTOENROLL | ENR automated enrollment batches |  |  | PUB |
| RETURN FEE / RETRY PYMT | Return-fee entries / reinitiated entries |  |  | RULES |

ODFIs are not required to verify PAYROLL/PURCHASE use; RDFIs may use them for fraud monitoring.

## Addenda type codes (Addenda 2–3)

Authority: RULES.

| Type | Used for |
| --- | --- |
| 02 | Card entries: POS, SHR, MTE |
| 05 | Payment related information: PPD, CCD, WEB, CIE, CTX and others |
| 10–18 | IAT (10–16 mandatory; 17 remittance; 18 foreign correspondent bank) |
| 98 | Notification of Change (COR) |
| 99 | Returns, dishonored and contested dishonored returns |

## Return reason codes (partial)

Authority: RULES. Partial list; confirm codes and timeframes against Rules Appendix Four. 2 banking days = available to ODFI by opening of business on the 2nd banking day after settlement; extended return = 60 calendar days.

| Code | Meaning | Window |
| --- | --- | --- |
| R01 | Insufficient funds | 2 banking days |
| R02 | Account closed | 2 banking days |
| R03 | No account / unable to locate account | 2 banking days |
| R04 | Invalid account number structure | 2 banking days |
| R05 | Unauthorized debit to consumer account using a corporate SEC code | 60 calendar days |
| R06 | Returned per ODFI request | Per Rules |
| R07 | Authorization revoked by customer | 60 calendar days |
| R10 | Customer advises not authorized | 60 calendar days |
| R29 | Corporate customer advises not authorized | 2 banking days |
| R61, R67–R70 | Dishonored returns (ODFI) | Per Rules |
| R71–R77 | Contested dishonored returns (RDFI) | Per Rules |

## NOC change codes (partial)

Authority: RULES.

| Code | Meaning |
| --- | --- |
| C01 | Incorrect account number |
| C02 | Incorrect routing number |
| C03 | Incorrect routing and account number |
| C05 | Incorrect transaction code |
| C61–C69 | Refused NOC codes (ODFI) |

