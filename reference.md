# ACH File Intelligence — full reference

Single-page edition of https://kapilbhagavatula.github.io/ACH-file-reference/ · generated 2026-11-29

> **Disclaimer.** Directional reference based on publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not the Nacha Operating Rules and not legal or compliance advice. Content that exists only in the licensed Operating Rules is deliberately not reproduced. Must be reviewed and approved by qualified Nacha experts (e.g., Accredited ACH Professionals, AAPs) before use. The author accepts no responsibility for any use, misuse, error or omission. All examples are fictional.

Source labels in brackets: [PUB] public Nacha guidance; [FED] Federal Reserve public material; [GOV] U.S. government public-domain material (e.g. Treasury Fiscal Service); [REC] common practice, not a Nacha rule; [UNV] unverified interpretation; [ILL] illustrative. Positions are 1-based and inclusive; every record is 94 characters. Field IDs (e.g. BH-07) are stable for citation.

## Contents

Part 1 — Guide (9 chapters) · Part 2 — Record layouts · Part 3 — SEC codes · Part 4 — Codes and values · Part 5 — Batching rules and scenarios · Part 6 — Validation rules · Part 7 — Return and NOC codes · Part 8 — Sources

## Part 1 — Guide

## How an ACH payment moves

An ACH payment is an instruction that travels in a file from the Originator's bank, through an ACH Operator, to the Receiver's bank. Every rule in a Nacha file exists to make that journey safe, traceable and reconcilable.

### The five participants

| Participant | Role | Example |
| --- | --- | --- |
| **Originator** | Authorizes the payment | An employer running payroll; a utility collecting bills |
| **ODFI** (Originating Depository Financial Institution) | The Originator's bank; builds and sends files | The employer's bank |
| **ACH Operator** | Receives files from ODFIs, sorts entries by receiving bank, delivers new files | The Federal Reserve (FedACH) or The Clearing House (EPN) |
| **RDFI** (Receiving Depository Financial Institution) | The Receiver's bank; posts or returns each entry | The employee's bank |
| **Receiver** | The account holder credited or debited | The employee |

```
Originator ──▶ ODFI ──file──▶ ACH Operator ──new files──▶ RDFI ──▶ Receiver
```

The instruction always flows from Originator to Receiver. Money flows the same way for a **credit** (payroll) and the opposite way for a **debit** (a bill collection).

> **Credit and debit are named from the Receiver's side.** A credit puts money into the Receiver's account; a debit takes money out. That is why a payroll file is a "credit file" even though the employer's money leaves its account. The transaction code on each entry always describes the Receiver's account: `22` means "credit the Receiver's checking account". [PUB]

### One hop at a time

An ODFI does not send a payment directly to each receiving bank. It sends one file to its ACH Operator, and the Operator reads the receiving bank's routing number on every entry, sorts entries from all incoming files, and builds new files for each RDFI. So a bank that consolidates millions of customer payments into a file doesn't need a separate file per destination: the File Header addresses the Operator, and each entry carries its own destination. (More in [File Header](https://kapilbhagavatula.github.io/ACH-file-reference/#guide-03-file-header).)

### When files move: the processing day

The processing schedule is set by the ACH Operators, not by the Nacha Rules. [PUB] An ODFI can transmit throughout the Operator's banking day; the **deadlines** decide which processing run a file makes.

FedACH's same-day schedule: [FED]

| Send by (ET) | Delivered to RDFIs (target) | Settles |
| --- | --- | --- |
| 10:30 a.m. | 12:00 noon | 1:00 p.m., same day |
| 2:45 p.m. | 4:00 p.m. | 5:00 p.m., same day |
| 4:45 p.m. | 5:30 p.m. | 6:00 p.m., same day |

Future-dated (next-day) entries use the same deadlines and settle at 8:30 a.m. ET on the effective date. The Fed's banking day for receiving ACH files runs from 3:00 a.m. ET to 2:59 a.m. ET the next calendar day.

> **Same Day ACH.** An entry settles the same day only if it arrives by a same-day deadline and its effective entry date is today. IAT and ENR entries, and entries over $1,000,000, are not eligible. Same-day files released after the last same-day deadline are processed as next-day items. Returns can use the same-day windows too. [FED]

> **In practice.** A bank sending many files a day needs a different File ID Modifier for each file with the same origin, destination and creation date. With A–Z and 0–9 that is 36 files a day, which is the practical ceiling to design around. [REC]


## Anatomy of a Nacha file

A Nacha file is plain fixed-width ASCII text. Every line — a **record** — is exactly 94 characters, and the first character says which kind of record it is. There are no delimiters: every field is found purely by its position. [PUB]

### Six record types, in a fixed order

```
1  File Header
5    Batch Header       ┐
6      Entry Detail     │  repeated for each batch
7      Addenda (opt.)   │
8    Batch Control      ┘
9  File Control
9999…9999  padding
```

| Type | Record | How many | Job |
| --- | --- | --- | --- |
| 1 | File Header | One per file | Who sent the file, to whom, when |
| 5 | Company/Batch Header | One per batch | The Originator, SEC code, purpose and intended settlement date shared by the batch |
| 6 | Entry Detail | One per payment | Receiver's bank and account, amount, direction, trace number |
| 7 | Addenda | Zero or more per entry | Extra information about the entry directly above it |
| 8 | Company/Batch Control | One per batch | Counts, hash and totals that prove the batch is intact |
| 9 | File Control | One per file | The same proof for the whole file |

Every header has a matching control record, like opening and closing tags. A file can hold many batches from many Originators, and a batch can hold many entries.

*Complete sample file: three batches, 20 lines:*

```
101 12345678011234567892611242015A094101SAMPLE BANK            ACME CORP                      
5220ACME CORP                           1123456789PPDPAYROLL   NOV 25261125   1123456780000001
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
6320730000249988776655       0000198725EMP0057        JAMES OKAFOR            1123456780000002
705PAY PERIOD 11/08-11/21 NET PAY                                                  00010000002
822000000300164000030000000000000000004437751123456789                         123456780000001
5225ACME CORP                           1123456789CCDINVOICE   NOV 25261125   1123456780000002
627053000031501234567        0001250000INV20261188    NORTHWIND SUPPLY LLC    1123456780000003
705RMR*IV*2026-1188**12500.00\                                                     00010000003
822500000200053000030000012500000000000000001123456789                         123456780000002
5225ACME CORP                           1123456789WEBPURCHASE        261125   1123456780000003
6270440000407700112233       0000008999ORD558812      PRIYA SHAH            S 0123456780000004
822500000100044000040000000089990000000000001123456789                         123456780000003
9000003000002000000060026100010000001258999000000443775                                       
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
9999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999
```

### Four formatting rules that apply everywhere

1. **Numeric fields** are unsigned, right-justified and zero-filled. $25.00 in a 10-position amount is `0000002500` — no decimal point, no comma, no minus sign. Debit or credit comes from the transaction code, never a sign.
2. **Alphanumeric fields** are left-justified and filled with spaces on the right: `ACME CORP` in 16 positions is `ACME CORP·······`.
3. **Code fields** use uppercase only.
4. **Blocking:** the total number of records must be a multiple of 10. [PUB]

> **Watch out: account numbers are alphanumeric.** The DFI Account Number (Entry Detail 13–29) is never zero-filled. A 4-digit account `1234` is written `1234` followed by 13 spaces. Adding leading zeros can turn it into a different number the receiving bank doesn't recognize, leading to an R03/R04 return or a change notice. Enter the number exactly as the bank issued it — including any leading zeros that are genuinely part of it — and pad with spaces. [PUB]

*A 4-digit account number, left-justified:*

```
6220910000191234             0000245050EMP0042        MARIA GARCIA            0123456780000001
```

### Blocking and padding

Records are counted in blocks of ten. If the file doesn't end on a multiple of ten, lines of 94 nines are added **after** the File Control record — never between batches — until it does.

- Every record counts toward the multiple: File Header and File Control included.
- A file already at 10, 20, 30… lines gets no padding; the most ever added is nine lines.
- The File Control's **Block Count** includes the padding (total lines ÷ 10), so the padding is worked out first and the Block Count written afterwards.
- Padding is never included in **Entry/Addenda Count**.

> **How parsers tell them apart.** The File Control and the padding both start with `9`. The File Control carries a batch count right after its 9 (`9000003…`); padding is nines from position 1 to 94. The first type-9 record is the File Control; any all-9 lines after it are filler. [PUB]

> **Ask your bank.** Whether each record ends with a line break (CR/LF) after its 94 characters, and how strictly blocking is enforced on files it receives, are set in each ODFI's file specification. [REC]


## File Header (record type 1)

The File Header opens every file and works like an envelope: who the file is for, who sent it, and when it was made. It is identical for every SEC code. Because its first three characters are constants — record type `1` and priority code `01` — every Nacha file begins with `101`. [PUB]

*File Header:*

```
101 12345678011234567892611242015A094101SAMPLE BANK            ACME CORP                      
```

**File Header** (record type `1`; applies to ALL)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FH-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 1. 1 |  |
| FH-02 | 2–3 | 2 | Priority Code | Numeric | Required | Always 01. 01 |  |
| FH-03 | 4–13 | 10 | Immediate Destination | Alphanumeric | Required | Blank + 9-digit routing number of the file's receiver (your ODFI, or the Fed/ACH Operator). Format: Space + 9-digit routing number (b TTTTAAAAC) | ` 123456780` |
| FH-04 | 14–23 | 10 | Immediate Origin | Alphanumeric | Required | Blank + sender's routing number; many ODFIs ask companies for their 10-character Company ID. Format: Space + 9-digit routing number, or a 10-character ID agreed with the ODFI | ` 123456780` |
| FH-05 | 24–29 | 6 | File Creation Date | Numeric | Required | YYMMDD. Format: YYMMDD | `261125` |
| FH-06 | 30–33 | 4 | File Creation Time | Numeric | Optional | HHMM, optional. Format: HHMM (24-hour) | `2015` |
| FH-07 | 34 | 1 | File ID Modifier | Alphanumeric | Required | A–Z, 0–9: separates same-day files from the same origin to the same destination. A–Z; 0–9 | `A` |
| FH-08 | 35–37 | 3 | Record Size | Numeric | Required | Always 094. 094 |  |
| FH-09 | 38–39 | 2 | Blocking Factor | Numeric | Required | Always 10. 10 |  |
| FH-10 | 40 | 1 | Format Code | Numeric | Required | Always 1. 1 |  |
| FH-11 | 41–63 | 23 | Immediate Destination Name | Alphanumeric | Optional | Receiver's name, optional. |  |
| FH-12 | 64–86 | 23 | Immediate Origin Name | Alphanumeric | Optional | Sender's name, optional. |  |
| FH-13 | 87–94 | 8 | Reference Code | Alphanumeric | Optional | Sender's own use, optional. |  |

### Immediate Destination and Origin: one hop, not the final bank

The header addresses **the next processor**, not the payments' final banks.

- **Immediate Destination (4–13):** a blank, then the 9-digit routing number of whoever receives this file — your ODFI if you are a company sending to your bank, or the ACH Operator if you are a bank sending to the Fed. The leading blank exists because the field is 10 positions and a routing number is 9 digits. Drop it and every later field shifts one position; the file fails validation.
- **Immediate Origin (14–23):** a blank and the sender's routing number. Many ODFIs ask a company sending them a file to put its 10-character Company ID here instead — follow your ODFI's specification.

So a bank that consolidates millions of customers' payments into files throughout the day uses **its own routing number as the Origin and the ACH Operator's as the Destination** in every file, even though each entry goes to a different bank. The receiving bank of each payment is in its Entry Detail (positions 4–12); the Operator sorts entries by that field and builds new files for each RDFI, with itself as Origin.

> **The Federal Reserve's routing number.** There is no single public value to hard-code. The Fed's guides say only that the Immediate Destination must be the routing number of a Federal Reserve Bank, and the specific number is confirmed through each bank's FedACH arrangement and setup. Take it from your FedACH documentation, your ACH operations team, or positions 4–13 of a current production file. [FED]

> **Sending through a processor.** Under a FedACH "Alternate Access" arrangement, a sending point may place the originating bank's routing number in the Immediate Origin instead of its own, with each file specific to that one routing number. [FED]

### Many files a day: the File ID Modifier

Each file sent with the same origin, destination and creation date needs a different **File ID Modifier** (position 34): A, B, C … Z, then 0–9 — 36 values per day. FedACH screens incoming files for duplicates using header values (origin, destination, creation date and time, modifier) and, on its modernized platform, file totals, so a repeated modifier can get a legitimate second file held or rejected. [FED]

A bank sending seven files to the Fed in one day changes only the creation time (30–33), the modifier (34) and, optionally, its own Reference Code (87–94):

*Seven File Headers sent to the Fed on one day:*

```
101 FFFFFFFFF 1234567802611250200A094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00001
101 FFFFFFFFF 1234567802611250600B094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00002
101 FFFFFFFFF 1234567802611250930C094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00003
101 FFFFFFFFF 1234567802611251200D094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00004
101 FFFFFFFFF 1234567802611251430E094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00005
101 FFFFFFFFF 1234567802611251700F094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00006
101 FFFFFFFFF 1234567802611252100G094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00007
```

FFFFFFFFF is a placeholder: the real Federal Reserve routing number comes from each bank's FedACH setup.

> **What the rest of the line is.** `094`, `10` and `1` (positions 35–40) are constants telling the receiver this is a 94-character, blocked-by-10 Nacha file. The two 23-character names (41–86) are optional and space-filled — `FEDERAL RESERVE BANK` plus 3 spaces, `DIGITAL FIRST BANK` plus 5 — and a name longer than 23 characters is cut off. The Reference Code (87–94) is 8 characters for the sender's own tracking, such as an internal file sequence number; the Operator doesn't use it. [PUB]

### Common mistakes

- Missing the leading blank in Immediate Destination or Origin.
- Reusing a File ID Modifier on the same day.
- Writing the creation date as MMDDYY or YYYYMMDD instead of YYMMDD.
- Using a routing number that fails its check digit (see [Entry Detail](https://kapilbhagavatula.github.io/ACH-file-reference/#guide-05-entry-detail)). `123456789`, for example, is invalid: the check digit for `12345678` is `0`.


## Company/Batch Header (record type 5)

A batch is a group of entries that share one Originator, one SEC code, one purpose and one intended settlement date. The Batch Header states those shared facts once, and every entry beneath it inherits them. The layout is the same for every SEC code except IAT. [PUB]

*Batch Header — PPD payroll:*

```
5220ACME CORP                           1123456789PPDPAYROLL   NOV 25261125   1123456780000001
```

**Company/Batch Header** (record type `5`; applies to ALL except IAT)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BH-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 5. 5 |  |
| BH-02 | 2–4 | 3 | Service Class Code | Numeric | Required | 200 mixed, 220 credits only, 225 debits only. 200 mixed; 220 credits only; 225 debits only |  |
| BH-03 | 5–20 | 16 | Company Name | Alphanumeric | Required | Originator's name as the Receiver knows it; shows on statements. | `ACME CORP` |
| BH-04 | 21–40 | 20 | Company Discretionary Data | Alphanumeric | Optional | Originator/ODFI codes for special handling of the batch. |  |
| BH-05 | 41–50 | 10 | Company Identification | Alphanumeric | Required | Originator ID assigned by the ODFI. | `1123456789` |
| BH-06 | 51–53 | 3 | Standard Entry Class Code | Alphanumeric | Required | PPD, CCD, WEB, CIE… one per batch. PPD; CCD; WEB; CIE; TEL; CTX; IAT (own header); … |  |
| BH-07 | 54–63 | 10 | Company Entry Description | Alphanumeric | Required | The purpose shown to the Receiver. Some payments need a standard word: PAYROLL, PURCHASE, REVERSAL, ACCTVERIFY… | `PAYROLL` |
| BH-08 | 64–69 | 6 | Company Descriptive Date | Alphanumeric | Optional | Statement date in any format; not used in processing. | `NOV 25` |
| BH-09 | 70–75 | 6 | Effective Entry Date | Numeric | Required | YYMMDD intended settlement banking day. Format: YYMMDD; a valid banking day | `261125` |
| BH-10 | 76–78 | 3 | Settlement Date (Julian) | Numeric | Inserted by ACH Operator (leave blank) | Blank; inserted by the ACH Operator. |  |
| BH-11 | 79 | 1 | Originator Status Code | Alphanumeric | Required | Refers to the ODFI initiating the entry (Developer Guide wording). |  |
| BH-12 | 80–87 | 8 | Originating DFI Identification | Numeric | Required | First 8 digits of the ODFI routing number; first 8 of every trace number. | `12345678` |
| BH-13 | 88–94 | 7 | Batch Number | Numeric | Required | Ascending within the file; repeated in the Batch Control. | `0000001` |

### When entries can share a batch

Entries go in the same batch only when **all four** match: SEC code, Effective Entry Date, Company Identification and Company Entry Description. Change any one and a new batch starts. [PUB] Receiving bank, amount and debit-versus-credit don't matter — a batch freely mixes RDFIs, and Service Class `200` lets debits and credits share a batch.

| A customer's day | SEC | Effective date | Description | Batch |
| --- | --- | --- | --- | --- |
| Payroll to 500 employees | PPD | Nov 27 | PAYROLL | 1 |
| Vendor payments | CCD | Nov 27 | INVOICE | 2 |
| One urgent vendor payment, same day | CCD | Nov 25 | INVOICE | 3 |

**Who does the grouping depends on who builds the file.** A large corporate that sends its bank a Nacha file builds its own batches; the ODFI validates them and may hold or reject them, but rarely regroups. When customers instruct payments through online banking or an API — or a consumer clicks "transfer" — the ODFI's payment system builds the batches and chooses which outbound file and Fed window each goes in, based on effective date, same-day cutoffs, risk holds and its sending schedule. Either way, the ODFI controls the files it sends to the Operator and can combine many customers' batches in one file. [REC]

### Field by field, in practice

**Service Class Code (2–4).** `220` credits only, `225` debits only, `200` mixed. It must match the Batch Control. [PUB] Many banks keep credits and debits in separate batches to apply different risk checks. [REC]

**Company Name (5–20).** The name the Receiver sees on their statement — the field names date from ACH's corporate origins, but it means *the Originator's name, whoever that is*. When a consumer moves money from their bank to their own account elsewhere, the bank usually acts as Originator for the transfer service and uses a label the consumer will recognize (`DFB XFER` for our fictional Digital First Bank), or puts the consumer's own name there. An unrecognized name is a common trigger for "I didn't authorize this" disputes. [REC]

**Company Discretionary Data (21–40).** Twenty optional characters meaningful only to the Originator and ODFI — a program code, cost center, source-system ID, or a flag for which settlement account to offset. It applies to the whole batch; RDFIs receive it but need not act on it. [PUB]

**Company Identification (41–50).** Identifies the **Originator**, not an account, and is assigned by the ODFI. [PUB] One customer can use one ID across all its accounts, or the ODFI can assign several — to separate business lines (`ACME PAYROLL` vs `ACME BILLING`), give debits and credits different limits, or tie each ID to a settlement account. Receivers and their banks commonly block or allow debits by Company ID, so a customer collecting under several IDs may need each one allowed. Many ODFIs build the ID from a leading digit plus the company's tax ID; follow your ODFI's convention. [REC]

**SEC Code (51–53).** One per batch; it decides the rulebook — authorization, return windows and the Entry Detail layout. See [SEC codes](https://kapilbhagavatula.github.io/ACH-file-reference/#sec).

**Company Entry Description (54–63).** The purpose, shown on the Receiver's statement, in 10 characters. Usually the Originator's choice (`GAS BILL`, `INVOICE`), but some payments require a standard word: [PUB]

| Word | Required for |
| --- | --- |
| `PAYROLL` | PPD credits for wages, salaries and similar pay — tips, bonuses, commissions, payroll allotments to accounts like HSAs or IRAs. In the first 7 characters; the last 3 are optional (`PAYROLL 02`). Not pensions, expense reimbursements, tax refunds, dividends or vendor payments. Since March 20, 2026 |
| `PURCHASE` | Consumer debits for online purchases of physical goods (usually WEB), including recurring goods first bought online and Buy Now Pay Later installments. Not services, rent, utilities, insurance or memberships. Since March 20, 2026 |
| `ACCTVERIFY` | Micro-Entries used to validate an account |
| `REVERSAL` | Batches of reversing entries |
| `HCCLAIMPMT` | CCD Health Care EFT payments |
| `AUTOENROLL` | ENR automated enrollment batches |

ODFIs are not required to check PAYROLL and PURCHASE usage; RDFIs may use them in fraud monitoring.

> **Description vs addenda.** The Company Entry Description labels the whole batch ("these are invoice payments"); an addenda record carries the details of one payment ("this one pays invoice 2026-1188"). Ten characters can't hold an invoice number for each of 500 payments — that is why both exist. See [Addenda](https://kapilbhagavatula.github.io/ACH-file-reference/#guide-07-addenda-returns).

**Company Descriptive Date (64–69).** A date for the Receiver's statement in any format (`NOV 25`); not used in processing.

**Effective Entry Date (70–75) vs Settlement Date (76–78).** The Originator sets the Effective Entry Date (YYMMDD), the banking day it wants settlement — not a weekend or Fed holiday. The sender leaves the Settlement Date blank; the ACH Operator fills it with a three-digit Julian day once it knows when settlement will actually happen. An effective date of today, submitted before a same-day deadline, makes the batch Same Day ACH. [PUB]

**Originator Status Code (79).** One character that, in the Developer Guide's words, refers to the ODFI initiating the entry — it describes the bank, not the customer. Use the value your ODFI's file specification gives. [PUB]

**Originating DFI Identification (80–87) and Batch Number (88–94).** The ODFI's 8-digit routing identifier — also the first 8 digits of every trace number in the batch — and an ascending batch number that the Batch Control repeats. A bank with several routing numbers (after a merger, say) can send one file and use different ODFI IDs in different batches.


## Entry Detail (record type 6)

The Entry Detail record is the payment itself: who gets paid, at which bank, how much, and which way the money moves. The layout below is the PPD/CCD layout; WEB and CIE rearrange three fields (see [Core SEC codes](https://kapilbhagavatula.github.io/ACH-file-reference/#guide-06-core-sec-codes)). Positions 1–39 and 79–94 are the same for almost every SEC code. [PUB]

*Entry Detail — PPD credit:*

```
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
```

**Entry Detail — PPD / CCD layout** (record type `6`; applies to PPD, CCD)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ED_PPD_CCD-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |
| ED_PPD_CCD-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… See data/transaction_codes.json | `22` |
| ED_PPD_CCD-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. | `09100001` |
| ED_PPD_CCD-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. | `9` |
| ED_PPD_CCD-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. Format: Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_PPD_CCD-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. Format: Cents, no decimal point, zero-filled | `0000245050` |
| ED_PPD_CCD-07 | 40–54 | 15 | Individual ID Number / Identification Number | Alphanumeric | Optional | Originator's reference for the Receiver. |  |
| ED_PPD_CCD-08 | 55–76 | 22 | Individual Name / Receiving Company Name | Alphanumeric | Required | Receiver's name. |  |
| ED_PPD_CCD-09 | 77–78 | 2 | Discretionary Data | Alphanumeric | Optional | ODFI/Originator codes. |  |
| ED_PPD_CCD-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 none, 1 an addenda follows. 0; 1 |  |
| ED_PPD_CCD-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. Format: ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

### Transaction code: account type and direction

The first digit is the account type; the second says what the entry does. Like everything in the entry, it describes the **Receiver's** account. The eight codes Originators use every day are in Nacha's public Developer Guide: [PUB]

| | Checking | Savings |
| --- | --- | --- |
| **Credit** | **22** | **32** |
| Credit prenote | 23 | 33 |
| **Debit** | **27** | **37** |
| Debit prenote | 28 | 38 |

#### The complete pattern

Every transaction code follows the same two-digit logic. The full list below comes from the U.S. Treasury's Fiscal Service data registry, which is public domain, and matches the code tables banks publish for their customers. [GOV]

| First digit | Account |
| --- | --- |
| 2 | Checking (demand) |
| 3 | Savings |
| 4 | Bank general ledger |
| 5 | Loan |

| Second digit | Credit | Debit |
| --- | --- | --- |
| Return or NOC (sent back by the RDFI) | 1 | 6 |
| Live entry | 2 | 7 |
| Prenote | 3 | 8 |
| Zero-dollar with remittance data | 4 | 9 |

So **26** is a return or NOC for a checking debit, **43** a prenote for a general-ledger credit, **54** a zero-dollar loan credit. A few specifics: [GOV]

- **Loan accounts take credits only.** The one loan debit code, 55, is for reversing a credit sent in error; 56 is its return.
- **Zero-dollar codes (x4, x9)** carry remittance data with no money, for CCD and CTX (and IAT on the credit side). 24 and 34 are also used by ACK and ATX acknowledgments.
- **Prenote codes 23 and 33** are also used by the non-dollar DNE and ENR entries.
- **20 and 25** are reserved. **81–88** never appear in payment files: they're accounting records an ACH Operator sends banks in ADV advices.

Every code, with its meaning, is in the table on the [Codes and values](https://kapilbhagavatula.github.io/ACH-file-reference/#codes) page.

### The routing number and its check digit

The RDFI's 9-digit routing number is split: the first 8 digits go in **Receiving DFI Identification** (4–11) and the 9th — the check digit — in position 12. To check it, multiply the first 8 digits by **3, 7, 1, 3, 7, 1, 3, 7**, add the results, and the check digit is whatever brings the sum up to the next multiple of 10.

| Digits | 0 | 9 | 1 | 0 | 0 | 0 | 0 | 1 | Sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| × weight | 3 | 7 | 1 | 3 | 7 | 1 | 3 | 7 | |
| = | 0 | 63 | 1 | 0 | 0 | 0 | 0 | 7 | **71** → check digit **9** → `091000019` |

The 8-digit part is also what the [Entry Hash](https://kapilbhagavatula.github.io/ACH-file-reference/#guide-08-controls) adds up.

### Account number and amount

- **DFI Account Number (13–29):** 17 alphanumeric positions, left-justified, spaces after. Keep hyphens and genuine leading zeros exactly as the RDFI issued them; never zero-pad.
- **Amount (30–39):** cents, no decimal point. `$2,450.50` → `0000245050`. The field's maximum is $99,999,999.99; Same Day ACH separately caps entries at $1,000,000.

### Trace numbers: unique across batches

The ODFI gives every entry a 15-digit **trace number**: its 8-digit routing identifier (the Batch Header's positions 80–87) plus a 7-digit sequence. The sequence must be unique and ascend within the batch. [PUB] In practice it **keeps counting across batches** rather than restarting, so the 4th entry of batch 1 and the 4th entry of batch 2 never collide: [REC]

```
Batch 1                         Batch 2
entry 1 → 12345678 0000001      entry 1 → 12345678 0000005
entry 4 → 12345678 0000004      entry 4 → 12345678 0000008
```

- Addenda don't use up a sequence number; they repeat their entry's last 7 digits in positions 88–94.
- With a day-long counter, the third file of the day might start at `…0004501`. Every number is still unique and ascending.
- Uniqueness matters because returns and change notices identify the payment **only** by its original trace number.
- Seven digits allow 9,999,999 entries per ODFI ID; very high-volume banks reset the counter daily (and match returns on trace plus date) or spread volume across routing numbers.

### Prenotes

A prenotification is a zero-dollar entry (codes 23, 28, 33, 38) that tests the routing and account number before real money moves; if the details are wrong, nothing settles. Nacha's developer guidance: send a prenote at least three business days before the first live entry, and again whenever the account number or financial institution changes. [PUB]

> **Addenda indicator (79).** `1` if a type-7 record follows the entry, `0` if not. A mismatch is a format error, and the Batch Control's entry/addenda count won't reconcile.


## PPD, CCD, WEB and CIE

The SEC code in the Batch Header (51–53) is the batch's rulebook. It tells every bank whether the Receiver is a consumer or a business, how the payment was authorized, and which Entry Detail layout to read. These four codes share one 94-character skeleton and are covered here in full; everything below comes from Nacha's public developer guidance. [PUB]

| | PPD | CCD | WEB | CIE |
| --- | --- | --- | --- | --- |
| Name | Prearranged Payment and Deposit | Corporate Credit or Debit | Internet-Initiated / Mobile Entry | Customer Initiated Entry |
| Receiver | Consumer | Business | Consumer | Biller (a business) |
| Direction | Credit or debit | Credit or debit | Debits; credits only person-to-person | Credit only |
| Authorization (Developer Guide) | Obtained in writing; direct deposit may be oral or non-written | Agreement required for transfers between companies | Debits authorized over the internet or a wireless network, which may be "similarly authenticated"; P2P credits need no Receiver authorization | Presumed agreement between consumer and company or paying agent |
| Typical use | Payroll, recurring bill debits | Vendor payments, cash concentration, disbursement accounts | E-commerce, P2P apps | Paying a utility from your bank's bill pay |
| Addenda | 0 or 1 (PPD+) | 0 or 1 (CCD+) | 0 or 1 | 0 or 1 |
| Layout difference | Baseline | Fields 7–8 renamed | 77–78 = Payment Type Code | Name and ID swap places and sizes |

### PPD — Prearranged Payment and Deposit

The consumer workhorse: single or recurring consumer credits and debits. Credits cover payroll, pensions and refunds; debits are collections the consumer authorized in advance, such as an insurance premium or mortgage payment. Positions 40–54 hold the Individual Identification Number (an employee or customer number — not an SSN, since Receivers can see it) and 55–76 the Individual Name. Wage credits must use `PAYROLL`.

### CCD — Corporate Credit or Debit

Business to business: single or recurring corporate credits and debits for vendor payments, cash concentration, and payroll or other disbursement accounts. Same positions as PPD, different names: **Identification Number** (40–54) and **Receiving Company Name** (55–76). With one 05 addenda it's called **CCD+**, carrying remittance such as an invoice reference — or, for tax payments, the TXP convention, which is set by each taxing agency rather than by an official SEC code. Health-care claim payments use the description `HCCLAIMPMT`.

### WEB — Internet-Initiated / Mobile Entry

Consumer payments authorized online or in an app.

*Entry Detail — WEB debit:*

```
6270440000407700112233       0000008999ORD558812      PRIYA SHAH            S 0123456780000004
```

**Entry Detail — WEB layout** (record type `6`; applies to WEB)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ED_WEB-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |
| ED_WEB-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… See data/transaction_codes.json | `22` |
| ED_WEB-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. | `09100001` |
| ED_WEB-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. | `9` |
| ED_WEB-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. Format: Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_WEB-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. Format: Cents, no decimal point, zero-filled | `0000245050` |
| ED_WEB-07 | 40–54 | 15 | Individual Identification Number | Alphanumeric | Conditional | Optional on debits; on P2P credits, the sending consumer's name. |  |
| ED_WEB-08 | 55–76 | 22 | Individual Name | Alphanumeric | Required | Receiver's name. |  |
| ED_WEB-09 | 77–78 | 2 | Payment Type Code | Alphanumeric | Required | R recurring, S single entry. |  |
| ED_WEB-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 none, 1 an addenda follows. 0; 1 |  |
| ED_WEB-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. Format: ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

- **Payment Type Code (77–78)** replaces Discretionary Data: `R` recurring, `S` single.
- **Debits** are authorized over the internet or a wireless network (oral authorization by phone is a different code). An electronic authorization can meet the "in writing" requirement when it is displayed for the consumer to read, clearly identified as an authorization, and written in plain terms.
- **Credits** are person-to-person transfers only, and positions 40–54 must then identify the consumer who sent the money.
- Online purchases of physical goods must use `PURCHASE`.

### CIE — Customer Initiated Entry

The reverse of most consumer payments: **the consumer starts it**, by telling a bill-payment service provider (often their own bank's bill pay) to pay a biller. It's always a credit, sent to a business.

*CIE batch header and entry:*

```
5220BILLPAY SVC                         1987654321CIEBILL PMT        261125   1123456780000001
6220610000521000200030       0000015475SHAH PRIYA     4417-0098-2231          0123456780000001
```

**Entry Detail — CIE layout** (record type `6`; applies to CIE)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ED_CIE-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |
| ED_CIE-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… See data/transaction_codes.json | `22` |
| ED_CIE-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. | `09100001` |
| ED_CIE-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. | `9` |
| ED_CIE-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. Format: Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_CIE-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. Format: Cents, no decimal point, zero-filled | `0000245050` |
| ED_CIE-07 | 40–54 | 15 | Individual Name | Alphanumeric | Required | The consumer paying (only 15 characters). |  |
| ED_CIE-08 | 55–76 | 22 | Individual Identification Number | Alphanumeric | Required | Consumer's ID with the biller, e.g. account number on the bill. |  |
| ED_CIE-09 | 77–78 | 2 | Discretionary Data | Alphanumeric | Optional | ODFI/Originator codes. |  |
| ED_CIE-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 or 1. 0; 1 |  |
| ED_CIE-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. Format: ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

The name and ID **swap places and sizes**: the consumer's name moves to 40–54 and shrinks to 15 characters; the Individual Identification Number moves to 55–76 and grows to 22 — room for the consumer's **account number with the biller**, which is how the utility knows whose bill was paid. A bill-pay system that builds CIE entries with the PPD layout puts the name where the biller expects the account number, and the payment can't be applied.

### WEB or CIE? Pull versus push

Both start with a consumer online, but they run in opposite directions.

| | WEB debit | WEB credit (P2P) | CIE |
| --- | --- | --- | --- |
| Consumer's action | Lets a merchant or biller **pull** money | Tells an app to **push** money to a person | Tells their bank's bill pay to **push** money to a biller |
| Originator | Merchant or biller | P2P provider, for the consumer | Consumer, through the bill-pay provider |
| Receiver | The consumer | Another consumer | The biller |
| Sending bank | Merchant's bank | P2P provider's bank | Consumer's bank or bill-pay provider |

Paying the electric bill **on the utility's website** (you enter your bank details; the utility debits you) is a WEB debit. Paying the same bill **from your bank's bill pay** (your bank pushes a credit to the utility) is a CIE. The risk sits in different places: with a WEB debit the merchant pulled the money, so it carries the risk of the consumer disputing the debit; with a CIE the consumer pushed it, so disputes run through the bill-pay provider. [REC]

> **Is CIE only for bill payments?** The Developer Guide describes CIE as a consumer-initiated credit through a bill payment service provider to pay bills. A person paying another **person** is a WEB credit; a business paying a business is CCD. [PUB]

> **A consumer pays a business outside bill pay** — for example, adding a contractor as a payee and sending an ACH. This sits outside the Developer Guide's description of CIE, and the account details alone don't reveal whether the payee's account is a business or a personal one. Banks usually settle the classification in product design (asking "business or person?" when the payee is added) and confirm it with their Nacha experts. [UNV]

### Choosing the code

1. The Receiver is a business → **CCD**.
2. A consumer pushes a credit to a biller through bill pay → **CIE**.
3. A consumer authorized a debit online or in an app → **WEB** debit; consumer-to-consumer push → **WEB** credit.
4. Pre-arranged with a consumer some other way (a paper form, an employer setup) → **PPD**.


## Addenda, returns and change notices

The type 7 record carries additional information about a payment. This chapter covers the 05 addenda an Originator sends with PPD, CCD, WEB and CIE entries, and the two addenda banks use to send exceptions back: type 99 for returns and type 98 for Notifications of Change. The 98 and 99 layouts come from Nacha's public ISO 20022 guide to mapping returns and NOCs (August 2023). [PUB]

### The 05 addenda

An addenda belongs to the **one entry directly above it** — never to the batch. Three things tie it to that entry: it sits immediately beneath it, the entry's position 79 is `1`, and the addenda's positions 88–94 repeat the last 7 digits of the entry's trace number. Information about the whole batch goes in the Batch Header instead; there is no batch-level addenda. [PUB]

*Entry with its 05 addenda:*

```
6320730000249988776655       0000198725EMP0057        JAMES OKAFOR            1123456780000002
705PAY PERIOD 11/08-11/21 NET PAY                                                  00010000002
```

**Addenda — type 05 (payment related information)** (record type `7`; applies to PPD, CCD, WEB, CIE)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD05-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 7. |  |
| AD05-02 | 2–3 | 2 | Addenda Type Code | Numeric | Required | 05 payment information. 05 |  |
| AD05-03 | 4–83 | 80 | Payment Related Information | Alphanumeric | Optional | Free text or a standard format (X12, TXP, 835 TRN). |  |
| AD05-04 | 84–87 | 4 | Addenda Sequence Number | Numeric | Required | 0001 for the single addenda on PPD/CCD/WEB/CIE. 0001 for PPD/CCD/WEB/CIE |  |
| AD05-05 | 88–94 | 7 | Entry Detail Sequence Number | Numeric | Required | Last 7 digits of the related entry's trace number. |  |

PPD, CCD, WEB and CIE allow at most one addenda per entry, so the sequence number is `0001`. For these codes the addenda type code (positions 2–3) is always `05`. [PUB]

**What goes in the 80 characters.** Free text, or a standard format agreed between the parties:

- **B2B remittance (CCD+):** an invoice reference so the vendor can apply the cash, often written as an X12 segment such as `RMR*IV*2026-1188**12500.00\`.
- **Tax payments:** many taxing agencies accept ACH payments carrying a TXP addenda — a convention set by each agency, not an official SEC code. [PUB]
- **Consumer payments (PPD or WEB):** a policy, loan or utility account number, a pay period, or an order number.

> **Description vs addenda.** The Company Entry Description labels the whole batch in 10 characters ("these are invoice payments"); the addenda carries the details of one payment in 80 ("this one pays invoice 2026-1188"). Ten characters can't hold an invoice number for each of 500 payments — that is why both exist.

### Returns

When a receiving bank (RDFI) can't or won't post an entry, it **returns** it to the originating bank (ODFI) with a **return reason code** explaining why. The return is matched to the original payment by its original trace number — which is why every trace number must be unique. [REC]

The reason code is the part most teams work with day to day. Choosing between the account-related codes, using Nacha's own titles: [PUB]

| Situation | Code | Nacha title |
| --- | --- | --- |
| The number looks valid but the bank has no such account | R03 | No Account / Unable to Locate Account |
| The number can't be valid (wrong length or format) | R04 | Invalid Account Number Structure |
| The account existed but is closed | R02 | Account Closed |
| Not enough money | R01 | Insufficient funds |
| The consumer says they never authorized the debit | R10 | Customer Advises Originator is Not Known to Receiver and/or Originator is Not Authorized by Receiver to Debit Receiver's Account |

Nacha monitors how often each Originator's entries come back; for example, its administrative return rate level of 3.0% covers R02, R03 and R04. [PUB]

All 70 return reason codes, with Nacha's official titles and grouped by category, are on the [Return and NOC codes](https://kapilbhagavatula.github.io/ACH-file-reference/#returns) page.

#### How a return entry is built

A return is a new entry, sent by the RDFI, that copies the original and changes only what's needed to send it back. Per Nacha's public mapping guide, every field stays as it was in the original **unless** listed here: [PUB]

| Record | What changes |
| --- | --- |
| Batch Header | Originating DFI Identification (80–87) becomes the returning bank's routing number; Originator Status Code (79) reflects the returning bank; it assigns its own Batch Number (88–94) |
| Entry Detail | Transaction Code (2–3) changes to the matching return code (see below); Receiving DFI Identification and Check Digit (4–12) become the **original ODFI**, so the return is routed back; the returning bank assigns a new Trace Number (80–94) |
| Addenda | A type 99 addenda is added, carrying the return reason code, the **original** trace number and the original RDFI |

Everything else — SEC code, Company Name and ID, Company Entry Description, account number, amount, name and ID — is copied from the original, so the Originator recognizes its own payment. Because the batch header is copied, a returned PPD entry comes back in a PPD batch. [PUB]

**Which transaction code a return uses.** Change the second digit of the original code to 1 for a credit or 6 for a debit; the account digit stays the same: [GOV]

| Original entry | Original codes | Return or NOC code |
| --- | --- | --- |
| Checking credit | 22, 23, 24 | 21 |
| Checking debit | 27, 28, 29 | 26 |
| Savings credit | 32, 33, 34 | 31 |
| Savings debit | 37, 38, 39 | 36 |
| General-ledger credit / debit | 42–44 / 47–49 | 41 / 46 |
| Loan credit / debit | 52–54 / 55 | 51 / 56 |

The same codes are used for NOCs. Here is a complete return of the first payroll credit from the sample file — code 22 becomes 21, and positions 4–12 now point back to the original ODFI:

*Return of the first payroll entry (R03): entry detail and type 99 addenda:*

```
6211234567804433221100       0000245050EMP0042        MARIA GARCIA            1091000010000001
799R03123456780000001      09100001                                            091000010000001
```

The entry is copied from the original except: transaction code 22 → 21 (return of a checking credit), positions 4–12 now hold the original ODFI (12345678 + check digit), and the returning bank's own trace number. Positions 80–94 of the addenda show the return entry's own trace number, as bank file specifications commonly do; Nacha's public mapping guide shows this field as 'leave blank'. Confirm with your ACH processor.

**Addenda — type 99 (return)** (record type `7`; applies to Return entries)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD99-01 | 1 | 1 | Record Type Code | Numeric | Mandatory | Always 7. 7 |  |
| AD99-02 | 2–3 | 2 | Addenda Type Code | Numeric | Mandatory | 99 identifies a return addenda. 99 |  |
| AD99-03 | 4–6 | 3 | Return Reason Code | Alphanumeric | Mandatory | Why the entry is being returned, e.g. R01, R03. Titles are on the Return and NOC codes page. | `R03` |
| AD99-04 | 7–21 | 15 | Original Entry Trace Number | Numeric | Mandatory | The trace number of the entry being returned, copied from the original. This is what matches the return to the payment. | `091000010000001` |
| AD99-05 | 22–27 | 6 | Date of Death | Numeric | Optional | YYMMDD; used only when the return reason concerns a deceased account holder, otherwise blank. |  |
| AD99-06 | 28–35 | 8 | Original Receiving DFI Identification | Numeric | Required | First 8 digits of the routing number the original entry was sent to (the returning bank). |  |
| AD99-07 | 36–79 | 44 | Addenda Information | Alphanumeric | Optional | Free-form information from the returning institution. |  |
| AD99-08 | 80–94 | 15 | Trace Number | Numeric | Mandatory | In Nacha's public ISO 20022 mapping guide this field is shown as "leave blank" (not carried into the ISO message). Bank file specifications commonly show the return or NOC entry's own trace number here; confirm with your ACH processor. |  |

**Matching a return.** The ODFI matches on the Original Entry Trace Number (positions 7–21), not on the return's own trace number. That is why every trace number an ODFI sends must be unique. [REC]

**Dishonored and contested returns.** An ODFI can dishonor a return that was sent wrongly (codes R61–R70), and the RDFI can contest that (R71–R77). Their titles are on the Return and NOC codes page; their record layouts aren't in Nacha's free material, so they aren't covered here.

### Notifications of Change

A **Notification of Change (NOC)** means the payment **posted**, but some of the information was wrong: the RDFI tells the ODFI what to correct before the next payment. Each NOC carries a **change code** — C01 for an incorrect account number, C02 for an incorrect routing number, C05 for an incorrect transaction code, and so on. The full list with Nacha's titles is on the [Return and NOC codes](https://kapilbhagavatula.github.io/ACH-file-reference/#returns) page. Originators should update their records before sending more entries to that account. [PUB]

An automated NOC travels as a **COR** entry (the SEC code for Notifications of Change and refused NOCs). Its entry detail has the same layout as a PPD or CCD entry, uses the return/NOC transaction code (21, 26, 31, 36…), and moves no money: a non-zero amount on a NOC is an error under return code R19. The correction itself is in a type 98 addenda: [PUB]

*NOC addenda (type 98) — C01, corrected account number:*

```
798C01123456780000001      091000011234567890                                  091000010000002
```

The corrected account number sits left-justified in positions 36–64.

**Addenda — type 98 (Notification of Change)** (record type `7`; applies to NOC (COR) entries)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD98-01 | 1 | 1 | Record Type Code | Numeric | Mandatory | Always 7. 7 |  |
| AD98-02 | 2–3 | 2 | Addenda Type Code | Numeric | Mandatory | 98 identifies a Notification of Change addenda. 98 |  |
| AD98-03 | 4–6 | 3 | Change Code | Alphanumeric | Mandatory | What needs correcting, e.g. C01 (account number), C02 (routing number). Titles are on the Return and NOC codes page. | `C01` |
| AD98-04 | 7–21 | 15 | Original Entry Trace Number | Numeric | Mandatory | The trace number of the entry the change refers to, copied from the original. |  |
| AD98-05 | 22–27 | 6 | Reserved | Alphanumeric | n/a | Leave blank. |  |
| AD98-06 | 28–35 | 8 | Original Receiving DFI Identification | Numeric | Required | First 8 digits of the routing number the original entry was sent to. |  |
| AD98-07 | 36–64 | 29 | Corrected Data | Alphanumeric | Mandatory | The correct information (for example the right account number), left-justified. What goes here depends on the change code. |  |
| AD98-08 | 65–79 | 15 | Reserved | Alphanumeric | n/a | Leave blank. |  |
| AD98-09 | 80–94 | 15 | Trace Number | Numeric | Mandatory | In Nacha's public ISO 20022 mapping guide this field is shown as "leave blank" (not carried into the ISO message). Bank file specifications commonly show the return or NOC entry's own trace number here; confirm with your ACH processor. |  |

**The Corrected Data field (36–64)** holds only what's changing — for C01 the right account number, for C02 the right routing number. Change codes that correct several things at once put them side by side in this field; check your bank's specification for the exact arrangement.

### A file is only half the picture

Sending, returning and correcting payments involves timing, liability and operational rules that sit outside the file format. Those are governed by the Nacha Operating Rules and each bank's agreements, and should be confirmed with qualified Nacha experts (for example, Accredited ACH Professionals).


## Controls: Batch Control, File Control and padding

Control records are checksums written in plain text. Whoever receives a file recounts the entries, re-adds the dollars and recomputes the hash; if anything disagrees, the batch or the whole file is rejected. They are how a single dropped, duplicated or altered record gets caught. [PUB]

### Batch Control (type 8)

*Batch Control — batch 1:*

```
822000000300164000030000000000000000004437751123456789                         123456780000001
```

**Company/Batch Control** (record type `8`; applies to ALL)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 8. |  |
| BC-02 | 2–4 | 3 | Service Class Code | Numeric | Required | Same as the Batch Header. |  |
| BC-03 | 5–10 | 6 | Entry/Addenda Count | Numeric | Required | Type 6 + type 7 records in the batch. |  |
| BC-04 | 11–20 | 10 | Entry Hash | Numeric | Required | Sum of 8-digit RDFI IDs, rightmost 10 digits. |  |
| BC-05 | 21–32 | 12 | Total Debit Entry Dollar Amount | Numeric | Required | Cents. |  |
| BC-06 | 33–44 | 12 | Total Credit Entry Dollar Amount | Numeric | Required | Cents. |  |
| BC-07 | 45–54 | 10 | Company Identification | Alphanumeric | Required | Same as the Batch Header. |  |
| BC-08 | 55–73 | 19 | Message Authentication Code | Alphanumeric | Optional | Optional, usually blank. |  |
| BC-09 | 74–79 | 6 | Reserved | Blank | Reserved (blank) | Blanks. |  |
| BC-10 | 80–87 | 8 | Originating DFI Identification | Numeric | Required | Same as the Batch Header. |  |
| BC-11 | 88–94 | 7 | Batch Number | Numeric | Required | Same as the Batch Header. |  |

This control closes batch 1 of the sample file: 2 entries plus 1 addenda (`000003`), a hash of `0016400003`, no debits and $4,437.75 of credits. It repeats the header's Service Class Code, Company ID, ODFI ID and Batch Number so it can be matched to its header; the Company Entry Description appears only in the header.

### File Control (type 9)

*File Control:*

```
9000003000002000000060026100010000001258999000000443775                                       
```

**File Control** (record type `9`; applies to ALL)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FC-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 9. |  |
| FC-02 | 2–7 | 6 | Batch Count | Numeric | Required | Number of batches. |  |
| FC-03 | 8–13 | 6 | Block Count | Numeric | Required | All lines incl. padding ÷ 10. |  |
| FC-04 | 14–21 | 8 | Entry/Addenda Count | Numeric | Required | All type 6 + 7 records. |  |
| FC-05 | 22–31 | 10 | Entry Hash | Numeric | Required | Sum of batch hashes, rightmost 10 digits. |  |
| FC-06 | 32–43 | 12 | Total Debit Entry Dollar Amount in File | Numeric | Required | Cents. |  |
| FC-07 | 44–55 | 12 | Total Credit Entry Dollar Amount in File | Numeric | Required | Cents. |  |
| FC-08 | 56–94 | 39 | Reserved | Blank | Reserved (blank) | Blanks. |  |

### The Entry Hash

Add up the 8-digit **Receiving DFI Identification** (Entry Detail 4–11) of every entry — not addenda — and keep the **rightmost 10 digits**. The file's hash is the sum of the batch hashes, truncated the same way.

| Entry | SEC | RDFI ID |
| --- | --- | --- |
| Maria Garcia | PPD | 09100001 |
| James Okafor | PPD | 07300002 |
| Northwind Supply | CCD | 05300003 |
| Priya Shah | WEB | 04400004 |
| **File hash** | | **26100010 → `0026100010`** |

Overflow is normal: a 12-digit sum such as `123456789012` becomes `3456789012`. Summing routing numbers is a cheap way to catch a dropped, duplicated or misrouted entry — change any entry's RDFI and the hash changes.

### What gets counted where

| Count | Includes | Excludes |
| --- | --- | --- |
| Entry/Addenda Count | Type 6 and type 7 records | Headers, controls, padding |
| Debit and credit totals | Amounts in cents, by transaction-code side (Receiver's view); prenotes add $0 | — |
| Block Count | **Every** line, padding included, ÷ 10 | — |

A file with 23 records before padding becomes 30 lines: Block Count `000003` (blocks of 10, not lines). Padding goes **after** the File Control, so the padding is worked out first and the Block Count written afterwards.

### Balanced and unbalanced files

- **Unbalanced** (most common for corporate files): only the Originator's payments are in the file; the ODFI books the offsetting entry to the Originator's account internally.
- **Balanced:** the offset is an entry **inside** the file — for example, a payroll file ending with a `27` debit to the employer's own account equal to all the credits — so total debits equal total credits. For that one entry the employer is the Receiver.

The ODFI decides which it accepts. [REC]


## Other SEC codes

Nacha defines 23 SEC codes. Its public developer guide calls twelve of them commonly used; the other eleven are specialized or non-monetary (the full list is defined in Nacha's public March 2025 Request for Comment). Four — PPD, CCD, WEB and CIE — are covered in detail in this reference. The other nineteen are described below by what they are for only. [PUB]

All of them share the same File Header, Batch Header (except IAT), Batch Control, File Control and padding described in this guide.

#### The other commonly used codes

| Code | Name | What it's for |
| --- | --- | --- |
| ARC | Accounts Receivable Entry | A single debit that converts an eligible bill-payment check received by mail, at a lockbox, or in person |
| BOC | Back Office Conversion | A single debit based on a check taken at the point of purchase or a manned bill-payment location, converted later in back-office processing |
| CTX | Corporate Trade Exchange | Single or recurring business credits or debits that need extensive remittance: an entry can carry up to 9,999 addenda records, often used between trading partners |
| IAT | International ACH Transaction | Any entry involving a financial agency's office outside U.S. territorial jurisdiction; not eligible for Same Day ACH |
| POP | Point of Purchase | A single debit based on a check provided at a point of purchase or manned bill-payment location |
| POS | Point of Sale | A debit initiated at an electronic terminal using a merchant-issued card or access device |
| RCK | Re-presented Check Entry | A single debit that re-presents a check returned for insufficient or uncollected funds |
| TEL | Telephone-Initiated Entry | A single or recurring consumer debit authorized orally by telephone; no addenda allowed |

#### Specialized and non-monetary codes

Most teams never originate these, but they turn up in files a bank receives. "Non-monetary" means the entry carries information, not money. [PUB]

| Code | Name | What it's for |
| --- | --- | --- |
| ACK | ACH Payment Acknowledgment | Optional non-monetary entry an RDFI sends to acknowledge a CCD credit |
| ADV | Automated Accounting Advice | Optional non-monetary advice from an ACH Operator giving a bank its ACH accounting information |
| ATX | Financial EDI Acknowledgment | Optional non-monetary entry an RDFI sends to acknowledge a CTX credit |
| COR | Notification of Change or Refused NOC | Automated NOC from an RDFI, or a refused NOC sent back by an ODFI — see [chapter 7](https://kapilbhagavatula.github.io/ACH-file-reference/#guide-07-addenda-returns) |
| DNE | Death Notification Entry | Non-monetary notice from a federal agency to a bank that a Receiver has died |
| ENR | Automated Enrollment Entry | Non-monetary entry a bank sends to enroll an account holder with a federal agency for government payments |
| MTE | Machine Transfer Entry | Consumer deposits and withdrawals made at an ATM |
| SHR | Shared Network Transaction | Like POS, but processed through a shared network under an extra agreement between the banks |
| TRC | Check Truncation Entry | Debit for a single check under a check truncation program |
| TRX | Check Truncation Entries Exchange | Debit covering multiple checks drawn on the same bank under a check truncation program |
| XCK | Destroyed Check Entry | Debit for an eligible check that was destroyed before it could be collected |

### When to reach for one of these

- **One payment settles many invoices** and the vendor wants structured remittance → **CTX** instead of CCD.
- **A foreign financial institution is involved anywhere in the payment** — even if your ACH leg is domestic, such as a U.S. company paying a supplier abroad through its U.S. bank → **IAT**. IAT entries carry several mandatory addenda (seven to twelve per entry, per Nacha's public IAT data-element guide) with the parties' names, addresses and banks. [PUB]
- **A consumer authorizes a debit by phone** → **TEL**, not WEB.
- **A paper check is being converted into an ACH debit** → **ARC**, **BOC** or **POP**, depending on where and how the check was received; **RCK** for re-presenting a returned check.
- **A card or access device at a merchant terminal** → **POS**.

For the field layouts and rules of these codes, consult the Nacha Operating Rules or your bank's ACH file specification, and confirm with qualified Nacha experts.

The [SEC code explorer](https://kapilbhagavatula.github.io/ACH-file-reference/#sec) lists all 23 side by side.


## Part 2 — Record layouts

**File Header** (record type `1`; applies to ALL)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FH-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 1. 1 |  |
| FH-02 | 2–3 | 2 | Priority Code | Numeric | Required | Always 01. 01 |  |
| FH-03 | 4–13 | 10 | Immediate Destination | Alphanumeric | Required | Blank + 9-digit routing number of the file's receiver (your ODFI, or the Fed/ACH Operator). Format: Space + 9-digit routing number (b TTTTAAAAC) | ` 123456780` |
| FH-04 | 14–23 | 10 | Immediate Origin | Alphanumeric | Required | Blank + sender's routing number; many ODFIs ask companies for their 10-character Company ID. Format: Space + 9-digit routing number, or a 10-character ID agreed with the ODFI | ` 123456780` |
| FH-05 | 24–29 | 6 | File Creation Date | Numeric | Required | YYMMDD. Format: YYMMDD | `261125` |
| FH-06 | 30–33 | 4 | File Creation Time | Numeric | Optional | HHMM, optional. Format: HHMM (24-hour) | `2015` |
| FH-07 | 34 | 1 | File ID Modifier | Alphanumeric | Required | A–Z, 0–9: separates same-day files from the same origin to the same destination. A–Z; 0–9 | `A` |
| FH-08 | 35–37 | 3 | Record Size | Numeric | Required | Always 094. 094 |  |
| FH-09 | 38–39 | 2 | Blocking Factor | Numeric | Required | Always 10. 10 |  |
| FH-10 | 40 | 1 | Format Code | Numeric | Required | Always 1. 1 |  |
| FH-11 | 41–63 | 23 | Immediate Destination Name | Alphanumeric | Optional | Receiver's name, optional. |  |
| FH-12 | 64–86 | 23 | Immediate Origin Name | Alphanumeric | Optional | Sender's name, optional. |  |
| FH-13 | 87–94 | 8 | Reference Code | Alphanumeric | Optional | Sender's own use, optional. |  |

**Company/Batch Header** (record type `5`; applies to ALL except IAT)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BH-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 5. 5 |  |
| BH-02 | 2–4 | 3 | Service Class Code | Numeric | Required | 200 mixed, 220 credits only, 225 debits only. 200 mixed; 220 credits only; 225 debits only |  |
| BH-03 | 5–20 | 16 | Company Name | Alphanumeric | Required | Originator's name as the Receiver knows it; shows on statements. | `ACME CORP` |
| BH-04 | 21–40 | 20 | Company Discretionary Data | Alphanumeric | Optional | Originator/ODFI codes for special handling of the batch. |  |
| BH-05 | 41–50 | 10 | Company Identification | Alphanumeric | Required | Originator ID assigned by the ODFI. | `1123456789` |
| BH-06 | 51–53 | 3 | Standard Entry Class Code | Alphanumeric | Required | PPD, CCD, WEB, CIE… one per batch. PPD; CCD; WEB; CIE; TEL; CTX; IAT (own header); … |  |
| BH-07 | 54–63 | 10 | Company Entry Description | Alphanumeric | Required | The purpose shown to the Receiver. Some payments need a standard word: PAYROLL, PURCHASE, REVERSAL, ACCTVERIFY… | `PAYROLL` |
| BH-08 | 64–69 | 6 | Company Descriptive Date | Alphanumeric | Optional | Statement date in any format; not used in processing. | `NOV 25` |
| BH-09 | 70–75 | 6 | Effective Entry Date | Numeric | Required | YYMMDD intended settlement banking day. Format: YYMMDD; a valid banking day | `261125` |
| BH-10 | 76–78 | 3 | Settlement Date (Julian) | Numeric | Inserted by ACH Operator (leave blank) | Blank; inserted by the ACH Operator. |  |
| BH-11 | 79 | 1 | Originator Status Code | Alphanumeric | Required | Refers to the ODFI initiating the entry (Developer Guide wording). |  |
| BH-12 | 80–87 | 8 | Originating DFI Identification | Numeric | Required | First 8 digits of the ODFI routing number; first 8 of every trace number. | `12345678` |
| BH-13 | 88–94 | 7 | Batch Number | Numeric | Required | Ascending within the file; repeated in the Batch Control. | `0000001` |

**Entry Detail — PPD / CCD layout** (record type `6`; applies to PPD, CCD)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ED_PPD_CCD-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |
| ED_PPD_CCD-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… See data/transaction_codes.json | `22` |
| ED_PPD_CCD-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. | `09100001` |
| ED_PPD_CCD-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. | `9` |
| ED_PPD_CCD-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. Format: Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_PPD_CCD-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. Format: Cents, no decimal point, zero-filled | `0000245050` |
| ED_PPD_CCD-07 | 40–54 | 15 | Individual ID Number / Identification Number | Alphanumeric | Optional | Originator's reference for the Receiver. |  |
| ED_PPD_CCD-08 | 55–76 | 22 | Individual Name / Receiving Company Name | Alphanumeric | Required | Receiver's name. |  |
| ED_PPD_CCD-09 | 77–78 | 2 | Discretionary Data | Alphanumeric | Optional | ODFI/Originator codes. |  |
| ED_PPD_CCD-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 none, 1 an addenda follows. 0; 1 |  |
| ED_PPD_CCD-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. Format: ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

**Entry Detail — WEB layout** (record type `6`; applies to WEB)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ED_WEB-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |
| ED_WEB-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… See data/transaction_codes.json | `22` |
| ED_WEB-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. | `09100001` |
| ED_WEB-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. | `9` |
| ED_WEB-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. Format: Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_WEB-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. Format: Cents, no decimal point, zero-filled | `0000245050` |
| ED_WEB-07 | 40–54 | 15 | Individual Identification Number | Alphanumeric | Conditional | Optional on debits; on P2P credits, the sending consumer's name. |  |
| ED_WEB-08 | 55–76 | 22 | Individual Name | Alphanumeric | Required | Receiver's name. |  |
| ED_WEB-09 | 77–78 | 2 | Payment Type Code | Alphanumeric | Required | R recurring, S single entry. |  |
| ED_WEB-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 none, 1 an addenda follows. 0; 1 |  |
| ED_WEB-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. Format: ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

**Entry Detail — CIE layout** (record type `6`; applies to CIE)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ED_CIE-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |
| ED_CIE-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… See data/transaction_codes.json | `22` |
| ED_CIE-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. | `09100001` |
| ED_CIE-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. | `9` |
| ED_CIE-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. Format: Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_CIE-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. Format: Cents, no decimal point, zero-filled | `0000245050` |
| ED_CIE-07 | 40–54 | 15 | Individual Name | Alphanumeric | Required | The consumer paying (only 15 characters). |  |
| ED_CIE-08 | 55–76 | 22 | Individual Identification Number | Alphanumeric | Required | Consumer's ID with the biller, e.g. account number on the bill. |  |
| ED_CIE-09 | 77–78 | 2 | Discretionary Data | Alphanumeric | Optional | ODFI/Originator codes. |  |
| ED_CIE-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 or 1. 0; 1 |  |
| ED_CIE-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. Format: ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

**Addenda — type 05 (payment related information)** (record type `7`; applies to PPD, CCD, WEB, CIE)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD05-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 7. |  |
| AD05-02 | 2–3 | 2 | Addenda Type Code | Numeric | Required | 05 payment information. 05 |  |
| AD05-03 | 4–83 | 80 | Payment Related Information | Alphanumeric | Optional | Free text or a standard format (X12, TXP, 835 TRN). |  |
| AD05-04 | 84–87 | 4 | Addenda Sequence Number | Numeric | Required | 0001 for the single addenda on PPD/CCD/WEB/CIE. 0001 for PPD/CCD/WEB/CIE |  |
| AD05-05 | 88–94 | 7 | Entry Detail Sequence Number | Numeric | Required | Last 7 digits of the related entry's trace number. |  |

**Addenda — type 99 (return)** (record type `7`; applies to Return entries)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD99-01 | 1 | 1 | Record Type Code | Numeric | Mandatory | Always 7. 7 |  |
| AD99-02 | 2–3 | 2 | Addenda Type Code | Numeric | Mandatory | 99 identifies a return addenda. 99 |  |
| AD99-03 | 4–6 | 3 | Return Reason Code | Alphanumeric | Mandatory | Why the entry is being returned, e.g. R01, R03. Titles are on the Return and NOC codes page. | `R03` |
| AD99-04 | 7–21 | 15 | Original Entry Trace Number | Numeric | Mandatory | The trace number of the entry being returned, copied from the original. This is what matches the return to the payment. | `091000010000001` |
| AD99-05 | 22–27 | 6 | Date of Death | Numeric | Optional | YYMMDD; used only when the return reason concerns a deceased account holder, otherwise blank. |  |
| AD99-06 | 28–35 | 8 | Original Receiving DFI Identification | Numeric | Required | First 8 digits of the routing number the original entry was sent to (the returning bank). |  |
| AD99-07 | 36–79 | 44 | Addenda Information | Alphanumeric | Optional | Free-form information from the returning institution. |  |
| AD99-08 | 80–94 | 15 | Trace Number | Numeric | Mandatory | In Nacha's public ISO 20022 mapping guide this field is shown as "leave blank" (not carried into the ISO message). Bank file specifications commonly show the return or NOC entry's own trace number here; confirm with your ACH processor. |  |

**Addenda — type 98 (Notification of Change)** (record type `7`; applies to NOC (COR) entries)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AD98-01 | 1 | 1 | Record Type Code | Numeric | Mandatory | Always 7. 7 |  |
| AD98-02 | 2–3 | 2 | Addenda Type Code | Numeric | Mandatory | 98 identifies a Notification of Change addenda. 98 |  |
| AD98-03 | 4–6 | 3 | Change Code | Alphanumeric | Mandatory | What needs correcting, e.g. C01 (account number), C02 (routing number). Titles are on the Return and NOC codes page. | `C01` |
| AD98-04 | 7–21 | 15 | Original Entry Trace Number | Numeric | Mandatory | The trace number of the entry the change refers to, copied from the original. |  |
| AD98-05 | 22–27 | 6 | Reserved | Alphanumeric | n/a | Leave blank. |  |
| AD98-06 | 28–35 | 8 | Original Receiving DFI Identification | Numeric | Required | First 8 digits of the routing number the original entry was sent to. |  |
| AD98-07 | 36–64 | 29 | Corrected Data | Alphanumeric | Mandatory | The correct information (for example the right account number), left-justified. What goes here depends on the change code. |  |
| AD98-08 | 65–79 | 15 | Reserved | Alphanumeric | n/a | Leave blank. |  |
| AD98-09 | 80–94 | 15 | Trace Number | Numeric | Mandatory | In Nacha's public ISO 20022 mapping guide this field is shown as "leave blank" (not carried into the ISO message). Bank file specifications commonly show the return or NOC entry's own trace number here; confirm with your ACH processor. |  |

**Company/Batch Control** (record type `8`; applies to ALL)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| BC-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 8. |  |
| BC-02 | 2–4 | 3 | Service Class Code | Numeric | Required | Same as the Batch Header. |  |
| BC-03 | 5–10 | 6 | Entry/Addenda Count | Numeric | Required | Type 6 + type 7 records in the batch. |  |
| BC-04 | 11–20 | 10 | Entry Hash | Numeric | Required | Sum of 8-digit RDFI IDs, rightmost 10 digits. |  |
| BC-05 | 21–32 | 12 | Total Debit Entry Dollar Amount | Numeric | Required | Cents. |  |
| BC-06 | 33–44 | 12 | Total Credit Entry Dollar Amount | Numeric | Required | Cents. |  |
| BC-07 | 45–54 | 10 | Company Identification | Alphanumeric | Required | Same as the Batch Header. |  |
| BC-08 | 55–73 | 19 | Message Authentication Code | Alphanumeric | Optional | Optional, usually blank. |  |
| BC-09 | 74–79 | 6 | Reserved | Blank | Reserved (blank) | Blanks. |  |
| BC-10 | 80–87 | 8 | Originating DFI Identification | Numeric | Required | Same as the Batch Header. |  |
| BC-11 | 88–94 | 7 | Batch Number | Numeric | Required | Same as the Batch Header. |  |

**File Control** (record type `9`; applies to ALL)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| FC-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 9. |  |
| FC-02 | 2–7 | 6 | Batch Count | Numeric | Required | Number of batches. |  |
| FC-03 | 8–13 | 6 | Block Count | Numeric | Required | All lines incl. padding ÷ 10. |  |
| FC-04 | 14–21 | 8 | Entry/Addenda Count | Numeric | Required | All type 6 + 7 records. |  |
| FC-05 | 22–31 | 10 | Entry Hash | Numeric | Required | Sum of batch hashes, rightmost 10 digits. |  |
| FC-06 | 32–43 | 12 | Total Debit Entry Dollar Amount in File | Numeric | Required | Cents. |  |
| FC-07 | 44–55 | 12 | Total Credit Entry Dollar Amount in File | Numeric | Required | Cents. |  |
| FC-08 | 56–94 | 39 | Reserved | Blank | Reserved (blank) | Blanks. |  |

**Padding (filler) record** (record type `9`; applies to ALL)

| ID | Positions | Length | Field | Type | Requirement | Meaning | Example |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PAD-01 | 1–94 | 94 | Filler | Numeric | Required | All 9s after the File Control, to reach a multiple of 10 records. | `9999999999… (94 nines)` |

## Part 3 — SEC codes

All 23 SEC codes defined by Nacha (per its public March 2025 Request for Comment). PPD, CCD, WEB and CIE are covered field by field; the rest are described by purpose only.

| Code | Name | Purpose | Receiver | Direction | Coverage | Addenda |
| --- | --- | --- | --- | --- | --- | --- |
| ACK | ACH Payment Acknowledgment | Non-monetary entry an RDFI may send to acknowledge receipt of a CCD credit | Business (Originator) | Non-monetary | Overview | Not covered |
| ADV | Automated Accounting Advice | Non-monetary advice from an ACH Operator giving a DFI its ACH accounting information in machine-readable form; optional and on request | Financial institution | Non-monetary | Overview | Not covered |
| ARC | Accounts Receivable Entry | Single debit converting an eligible bill-payment check received by mail, at a lockbox, or in person | Consumer | Debit | Overview | Not covered |
| ATX | Financial EDI Acknowledgment | Non-monetary entry an RDFI may send to acknowledge receipt of a CTX credit | Business (Originator) | Non-monetary | Overview | Not covered |
| BOC | Back Office Conversion | Single debit based on a check taken at the point of purchase or a manned bill-payment location, converted later in back-office processing | Consumer or business | Debit | Overview | Not covered |
| CCD | Corporate Credit or Debit | Single or recurring corporate-to-corporate credit or debit: vendor payments, cash concentration, payroll or other disbursement accounts. May carry one addenda record (CCD+) | Business | Credit or debit | Detailed | 0 or 1 (type 05) |
| CIE | Customer Initiated Entry | Consumer-initiated credit through a bill payment service provider to pay bills | Business (biller) | Credit | Detailed | 0 or 1 (type 05) |
| COR | Notification of Change or Refused Notification of Change | Automated NOC sent by an RDFI when entry information is wrong, or a refused NOC sent back by an ODFI | Financial institution | Non-monetary | Overview | Not covered |
| CTX | Corporate Trade Exchange | Single or recurring corporate credit or debit that supports up to 9,999 addenda records, often used between trading partners | Business | Credit or debit | Overview | Up to 9,999 |
| DNE | Death Notification Entry | Non-monetary entry from a federal government agency telling an RDFI that a Receiver has died | Financial institution | Non-monetary | Overview | Not covered |
| ENR | Automated Enrollment Entry | Non-monetary entry from a DFI enrolling an account holder with a participating federal agency for government payments | Federal agency | Non-monetary | Overview | Not covered |
| IAT | International ACH Transaction | Entry involving a financial agency's office outside U.S. territorial jurisdiction. Not eligible for Same Day ACH | Any | Credit or debit | Overview | Required (see Nacha IAT guide) |
| MTE | Machine Transfer Entry | Consumer deposits or withdrawals made at an ATM | Consumer | Credit or debit | Overview | Not covered |
| POP | Point of Purchase | Single debit based on a check provided at a point of purchase or manned bill-payment location | Consumer | Debit | Overview | Not covered |
| POS | Point of Sale | Debit initiated at an electronic terminal using a merchant-issued card or access device | Consumer | Debit | Overview | Not covered |
| PPD | Prearranged Payment and Deposit | Single or recurring consumer credit or debit; authorization obtained in writing. Allows one addenda record (PPD+) | Consumer | Credit or debit | Detailed | 0 or 1 (type 05) |
| RCK | Re-presented Check Entry | Single debit re-presenting a check returned for insufficient or uncollected funds | Consumer | Debit | Overview | Not covered |
| SHR | Shared Network Transaction | Like POS, but processed through a shared network under an extra agreement between the banks | Consumer | Debit (and related credits) | Overview | Not covered |
| TEL | Telephone-Initiated Entry | Single or recurring consumer debit authorized orally by telephone; no addenda allowed | Consumer | Debit | Overview | None |
| TRC | Check Truncation Entry | Debit under a check truncation program for a single check | Consumer or business | Debit | Overview | Not covered |
| TRX | Check Truncation Entries Exchange | Debit under a check truncation program covering multiple checks drawn on the same bank | Consumer or business | Debit | Overview | Not covered |
| WEB | Internet-Initiated / Mobile Entry | Debits authorized over the internet or a wireless network (not oral telephone authorization); credits are person-to-person transfers | Consumer | Debit; credit only person-to-person | Detailed | 0 or 1 (type 05) |
| XCK | Destroyed Check Entry | Debit for an eligible check that was destroyed before collection | Consumer or business | Debit | Overview | Not covered |

## Part 4 — Codes and values

### Transaction codes

First digit = account type (2 checking, 3 savings, 4 general ledger, 5 loan; 8 = ADV accounting records). Second digit = what the entry does: 1/6 return or NOC, 2/7 live credit/debit, 3/8 prenote, 4/9 zero-dollar with remittance. Debit and credit describe the Receiver's account. PUB codes are from Nacha's Developer Guide; GOV codes from the U.S. Treasury Fiscal Service data registry (public domain), matching public bank guides.

| Code | Account | Kind | Meaning | Side | Source |
| --- | --- | --- | --- | --- | --- |
| 20 | Checking | Reserved | Reserved | — | GOV |
| 21 | Checking | Return or NOC | Return or NOC for a checking credit (original code 22, 23 or 24) | credit | GOV |
| 22 | Checking | Live entry | Credit | credit | PUB |
| 23 | Checking | Prenote | Credit prenote; also used for non-dollar DNE and ENR entries | credit | PUB |
| 24 | Checking | Zero-dollar | Zero-dollar credit with remittance data (CCD, CTX, IAT); also ACK and ATX acknowledgments | credit | GOV |
| 25 | Checking | Reserved | Reserved | — | GOV |
| 26 | Checking | Return or NOC | Return or NOC for a checking debit (original code 27, 28 or 29) | debit | GOV |
| 27 | Checking | Live entry | Debit | debit | PUB |
| 28 | Checking | Prenote | Debit prenote | debit | PUB |
| 29 | Checking | Zero-dollar | Zero-dollar debit with remittance data (CCD, CTX) | debit | GOV |
| 31 | Savings | Return or NOC | Return or NOC for a savings credit (original code 32, 33 or 34) | credit | GOV |
| 32 | Savings | Live entry | Credit | credit | PUB |
| 33 | Savings | Prenote | Credit prenote; also used for non-dollar DNE and ENR entries | credit | PUB |
| 34 | Savings | Zero-dollar | Zero-dollar credit with remittance data (CCD, CTX, IAT); also ACK and ATX acknowledgments | credit | GOV |
| 36 | Savings | Return or NOC | Return or NOC for a savings debit (original code 37, 38 or 39) | debit | GOV |
| 37 | Savings | Live entry | Debit | debit | PUB |
| 38 | Savings | Prenote | Debit prenote | debit | PUB |
| 39 | Savings | Zero-dollar | Zero-dollar debit with remittance data (CCD, CTX) | debit | GOV |
| 41 | General ledger | Return or NOC | Return or NOC for a GL credit (original code 42, 43 or 44) | credit | GOV |
| 42 | General ledger | Live entry | Credit to a bank general-ledger account | credit | GOV |
| 43 | General ledger | Prenote | GL credit prenote | credit | GOV |
| 44 | General ledger | Zero-dollar | Zero-dollar GL credit with remittance data (CCD, CTX) | credit | GOV |
| 46 | General ledger | Return or NOC | Return or NOC for a GL debit (original code 47, 48 or 49) | debit | GOV |
| 47 | General ledger | Live entry | Debit to a bank general-ledger account | debit | GOV |
| 48 | General ledger | Prenote | GL debit prenote | debit | GOV |
| 49 | General ledger | Zero-dollar | Zero-dollar GL debit with remittance data (CCD, CTX) | debit | GOV |
| 51 | Loan | Return or NOC | Return or NOC for a loan credit (original code 52, 53 or 54) | credit | GOV |
| 52 | Loan | Live entry | Credit to a loan account (e.g. a loan payment) | credit | GOV |
| 53 | Loan | Prenote | Loan credit prenote | credit | GOV |
| 54 | Loan | Zero-dollar | Zero-dollar loan credit with remittance data (CCD, CTX) | credit | GOV |
| 55 | Loan | Live entry | Debit to a loan account — only to reverse a credit sent in error | debit | GOV |
| 56 | Loan | Return or NOC | Return or NOC for a loan debit (original code 55) | debit | GOV |
| 81 | ADV accounting | Accounting advice (ADV only) | Credit for ACH debits originated | credit | GOV |
| 82 | ADV accounting | Accounting advice (ADV only) | Debit for ACH credits originated | debit | GOV |
| 83 | ADV accounting | Accounting advice (ADV only) | Credit for ACH credits received | credit | GOV |
| 84 | ADV accounting | Accounting advice (ADV only) | Debit for ACH debits received | debit | GOV |
| 85 | ADV accounting | Accounting advice (ADV only) | Credit for ACH credits in rejected batches | credit | GOV |
| 86 | ADV accounting | Accounting advice (ADV only) | Debit for ACH debits in rejected batches | debit | GOV |
| 87 | ADV accounting | Accounting advice (ADV only) | Summary credit for respondent ACH activity | credit | GOV |
| 88 | ADV accounting | Accounting advice (ADV only) | Summary debit for respondent ACH activity | debit | GOV |

### Service Class Codes

| Code | Meaning |
| --- | --- |
| 200 | Mixed debits and credits |
| 220 | Credits only |
| 225 | Debits only |

### Required Company Entry Descriptions

| Value | Required when | Not for | Effective |
| --- | --- | --- | --- |
| PAYROLL | PPD credits for wages, salaries and similar compensation (tips, bonuses, commissions, payroll allotments e.g. HSA/IRA); leftmost 7 characters, last 3 optional | Pensions, expense reimbursements, tax refunds, dividends, vendor payments | 2026-03-20 |
| PURCHASE | Consumer debits (usually WEB) for online purchases of physical goods, incl. recurring goods first authorized online and BNPL installments | Services, rent, utilities, insurance, memberships | 2026-03-20 |
| ACCTVERIFY | Batches of Micro-Entries for account validation |  |  |
| REVERSAL | Batches of reversing entries |  |  |
| HCCLAIMPMT | CCD Health Care EFT Transactions |  |  |
| AUTOENROLL | ENR automated enrollment batches |  |  |

## Part 5 — Batching rules and scenarios

| ID | Rule | Statement | Source |
| --- | --- | --- | --- |
| BAT-001 | Batch key | Entries are batched together only when the SEC code, Effective Entry Date, Company Identification and Company Entry Description (batch descriptor) are identical; any variation in the batch header calls for a separate batch. | PUB |
| BAT-002 | One SEC code per batch | A batch carries exactly one SEC code (Batch Header 51–53). | PUB |
| BAT-003 | Service Class Code | 220 batches contain only credit-side transaction codes; 225 only debit-side; 200 may mix. | PUB |
| BAT-004 | Mixed entries | Debits and credits for the same batch key may share one 200 batch, or be split into 220 and 225 batches; which is preferred is an ODFI/institution choice. | REC |
| BAT-005 | Multiple originators | Each Originator (Company Identification) gets its own batches; one file can contain batches from many Originators. | PUB |
| BAT-006 | Batch numbering | Batch Number ascends within the file and is repeated in the Batch Control. | PUB |
| BAT-007 | Header/control match | Batch Control repeats Service Class Code, Company Identification, Originating DFI Identification and Batch Number from its header. | PUB |
| BAT-008 | Batch counts and totals | Batch Control Entry/Addenda Count = type 6 + type 7 records; Entry Hash = Σ RDFI IDs (4–11) mod 10^10; debit and credit totals in cents by transaction-code side. | PUB |
| BAT-009 | File totals | File Control: batch count, block count (all lines ÷ 10), entry/addenda count, hash = Σ batch hashes mod 10^10, debit and credit totals. | PUB |
| BAT-010 | Trace numbers | Trace number = ODFI 8-digit ID (Batch Header 80–87) + 7-digit sequence, assigned by the ODFI; ascending and unique. Continuing the sequence across batches and the day is common practice (REC). | PUB |
| BAT-011 | Blocking | Total records (incl. File Header and File Control) padded with all-9 records after the File Control to a multiple of 10. | PUB |
| BAT-012 | Same Day ACH | Same Day entries must be ≤ $1,000,000 each, must not use IAT, and must reach the originating bank's same-day deadline with a same-day effective date. | PUB |
| BAT-013 | Balanced files | A balanced file includes the offsetting entry to the Originator's own account so debits equal credits; unbalanced files leave the offset to the ODFI. ODFI decides which it accepts. | REC |
| BAT-015 | Addenda placement | An addenda immediately follows its entry, belongs to that entry only, and repeats the entry trace sequence in 88–94. | PUB |

### Scenario 1 — One originator, one SEC code, one batch

**Situation:** ACME pays three employees on the same date. **Grouping:** One batch: PPD · PAYROLL · Nov 27 · Company ID 1123456789. **Why:** All four batch-key values (BAT-001) are the same, and every entry is a credit, so Service Class 220 fits (BAT-003). **Controls:** Count 3, hash = 09100001 + 07300002 + 05300003, credits = $7,537.75, debits = 0.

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

Validation: all counts, hashes, totals and padding reconcile.

### Scenario 2 — One originator, multiple SEC codes

**Situation:** ACME pays payroll (to consumers) and collects an invoice from a business customer on the same date. **Grouping:** Two batches: PPD/PAYROLL and CCD/INVOICE. **Why:** The SEC code differs (and so does the description), so they cannot share a batch (BAT-001, BAT-002). Same Originator, so both batches carry the same Company ID. **Controls:** Batch 2 count = 2 (entry + addenda); file count = 4; file hash = sum of both batch hashes.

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

Validation: all counts, hashes, totals and padding reconcile.

### Scenario 3 — One originator, different effective entry dates

**Situation:** ACME runs regular payroll for Nov 27 and an off-cycle bonus for Nov 30. **Grouping:** Two batches, identical except BH 70–75. **Why:** Effective Entry Date is part of the batch key (BAT-001). A bonus is still compensation, so both use PAYROLL. **Controls:** Each batch reconciles independently; file totals add both.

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

Validation: all counts, hashes, totals and padding reconcile.

### Scenario 4 — Multiple originators consolidated into one file

**Situation:** The ODFI sends one file holding batches for three customers. **Grouping:** Three batches, one per Originator, one File Header and File Control. **Why:** Company Identification is part of the batch key, so each Originator has its own batches (BAT-005). The File Header names the sending bank and destination, not the Originators. **Controls:** Batch numbers 1–3; file batch count 3; file debits come only from CITY GAS, credits from the other two.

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

Validation: all counts, hashes, totals and padding reconcile.

### Scenario 5 — Mixed debit and credit entries

**Situation:** NORTHWIND settles with a trading partner: one credit and one debit on the same date, same description. **Grouping:** One batch with Service Class 200 (mixed). Alternative: split into a 220 and a 225 batch if the ODFI prefers. **Why:** Debit and credit share the batch key, so they may share a batch only under 200 (BAT-003). Splitting is an institution choice (BAT-004, REC). **Controls:** Batch debits $150.00 and credits $400.00 are both non-zero.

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

Validation: all counts, hashes, totals and padding reconcile.

### Scenario 6 — Separate batches for different company entry descriptions

**Situation:** ACME pays wages and reimburses employee expenses on the same date. **Grouping:** Two batches: PAYROLL and EXP REIMB. **Why:** The description is part of the batch key (BAT-001), and expense reimbursements are expressly excluded from PAYROLL (data/company_entry_descriptions.json). **Controls:** The same employee appears in both batches; that's fine, each entry has its own trace number.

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

Validation: all counts, hashes, totals and padding reconcile.

### Scenario 7 — Batch totals that do not reconcile

**Situation:** A batch control states a credit total that doesn't match the entries. **Grouping:** Same single batch as scenario 1 (2 entries). **Why:** The Batch Control credit total was keyed as $4,437.00 instead of the computed $4,437.75. **Controls:** Validation flags VR-012. Here the File Control was built from the actual entries, so a check that adds up the stated Batch Controls would also disagree with it. Typical outcome: the batch or file is rejected (institution policy).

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

- VR-012: Batch 1: total credits 000000443700 ≠ computed 000000443775

### Scenario 8 — File totals that do not reconcile

**Situation:** Every batch reconciles, but the File Control hash was copied from batch 1 only. **Grouping:** Two valid batches. **Why:** File Control hash must equal the sum of all batch hashes (BAT-009). **Controls:** Validation flags VR-015 on the File Control; typical outcome is file rejection.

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

- VR-015: File Control: entry hash 0009100001 ≠ computed 0015200006

### Scenario 9 — Incorrect Service Class Code

**Situation:** A credits-only (220) batch accidentally contains a debit. **Grouping:** Should be either 200, or two batches (220 for the credit, 225 for the debit). **Why:** 220 allows only credit-side codes (BAT-003, VR-020). Also check the business purpose: debiting an employee under PAYROLL is unusual and may need its own description. **Controls:** Totals reconcile, so only the service-class check catches it.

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

- VR-020: Line 4: debit code 27 in a 220 (credits-only) batch

### Scenario 10 — Incorrect entry/addenda count and hash

**Situation:** The batch control was generated before an addenda and a late entry were added. **Grouping:** One CCD batch with 2 entries and 1 addenda (count should be 3). **Why:** Count must include type 7 records (BAT-008); hash must include every entry's RDFI ID. **Controls:** Validation flags VR-010 (count 000001 vs 000003) and VR-011 (hash missing the late entry).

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

- VR-010: Batch 1: entry/addenda count 000001 ≠ computed 000003
- VR-011: Batch 1: entry hash 0004400004 ≠ computed 0010500009

## Part 6 — Validation rules

Typical outcome column is an engineering recommendation; actual handling is institution policy.

| ID | Check | Statement | Typical outcome |
| --- | --- | --- | --- |
| VR-001 | Record length | Every record is exactly 94 characters. | Reject file |
| VR-002 | Record sequence | Order: 1, then one or more (5, 6/7…, 8) batches, then 9, then padding. A 6/7 outside a batch, a 5 without its 8, or a second 1 is invalid. | Reject file |
| VR-003 | File Header constants | Priority 01, Record Size 094, Blocking Factor 10, Format Code 1. | Reject file |
| VR-004 | Routing check digit | Weights 3,7,1,3,7,1,3,7 on RDFI ID digits; check digit = (10 − sum mod 10) mod 10. | Reject entry/batch (institution policy) |
| VR-005 | Numeric fields | Numeric fields contain digits only, right-justified, zero-filled. | Reject |
| VR-006 | Trace prefix | Entry trace begins with the batch Originating DFI Identification (forward entries). | Reject batch |
| VR-007 | Addenda indicator | Indicator 1 ⇔ an addenda record follows the entry. | Reject batch |
| VR-008 | Addenda count limits | PPD, CCD and WEB: at most one 05 addenda per entry (CTX supports up to 9,999; TEL allows none). | Reject batch |
| VR-009 | Addenda sequence link | Addenda 88–94 = last 7 digits of the entry trace. | Reject batch |
| VR-010 | Batch count | Batch Control Entry/Addenda Count = actual type 6 + 7 records. | Reject batch |
| VR-011 | Batch hash | Batch Control Entry Hash = Σ RDFI IDs mod 10^10. | Reject batch |
| VR-012 | Batch totals | Batch Control debit and credit totals = sums by transaction-code side. | Reject batch |
| VR-013 | Header/control match | Service Class, Company ID, ODFI ID, Batch Number equal between 5 and 8. | Reject batch |
| VR-014 | File counts | File Control batch count, entry/addenda count equal actual counts. | Reject file |
| VR-015 | File hash and totals | File Control hash and totals equal sums of batch values. | Reject file |
| VR-016 | Block count | Block Count = total lines incl. padding ÷ 10; total lines multiple of 10. | Reject file |
| VR-017 | Padding | Only all-9 records after the File Control. | Reject file |
| VR-018 | SEC-specific layout | Entry fields interpreted per SEC code (WEB 77–78 Payment Type Code; CIE name/ID swap). | Reject entry |
| VR-019 | CIE credit-only | CIE entries use credit transaction codes only. | Reject entry |
| VR-020 | Service class consistency | 220 has no debit-side codes; 225 has no credit-side codes. | Reject batch |
| VR-021 | Prenote amount | Prenote transaction codes carry zero amount. | Reject entry |
| VR-022 | Required descriptions | PAYROLL / PURCHASE and other required descriptions used where required. | Institution policy |
| VR-023 | Same Day limit | Same Day entries ≤ $1,000,000 each; no IAT. | Reject/move to next day (institution policy) |
| VR-024 | Duplicate file | Origin, destination, creation date/time, File ID Modifier (and at FedACH, totals) identify duplicates. | Reject file |

## Part 7 — Return and NOC codes

Titles are Nacha's wording from its public ISO 20022 returns mapping guide (Aug 2023). Categories are this reference's own grouping. Return timeframes and usage rules are in the licensed Nacha Operating Rules and are not reproduced here. Codes added or changed after Aug 2023 may be missing.

| Code | Title (Nacha) | Category |
| --- | --- | --- |
| R01 | Insufficient funds | Funds |
| R02 | Account Closed | Account problem |
| R03 | No Account / Unable to Locate Account | Account problem |
| R04 | Invalid Account Number Structure | Account problem |
| R05 | Unauthorized Debit to Consumer Account Using Corporate SEC Code | Unauthorized or disputed debit |
| R06 | Returned per ODFI's Request | Refused or permissible return |
| R07 | Authorization Revoked by Customer | Unauthorized or disputed debit |
| R08 | Payment Stopped | Stop payment |
| R09 | Uncollected Funds | Funds |
| R10 | Customer Advises Originator is Not Known to Receiver and/or Originator is Not Authorized by Receiver to Debit Receiver's Account | Unauthorized or disputed debit |
| R11 | Customer Advises Entry Not in Accordance with the Terms of the Authorization | Unauthorized or disputed debit |
| R12 | Account Sold to Another DFI | Account problem |
| R13 | Invalid ACH Routing Number | Account problem |
| R14 | Representative Payee Deceased or Unable to Continue in That Capacity | Deceased |
| R15 | Beneficiary or Account Holder (Other Than a Representative Payee) Deceased | Deceased |
| R16 | Account Frozen / Entry Returned Per OFAC Instruction | Account problem |
| R17 | File Record Edit Criteria / Entry with Invalid Account Number Initiated Under Questionable Circumstances / Return of Improperly Initiated Reversal | Entry or file error |
| R18 | Improper Effective Entry Date | Entry or file error |
| R19 | Amount Field Error | Entry or file error |
| R20 | Non-Transaction Account | Account problem |
| R21 | Invalid Company Identification | Entry or file error |
| R22 | Invalid Individual ID Number | Entry or file error |
| R23 | Credit Entry Refused by Receiver | Refused or permissible return |
| R24 | Duplicate Entry | Entry or file error |
| R25 | Addenda Error | Entry or file error |
| R26 | Mandatory Field Error | Entry or file error |
| R27 | Trace Number Error | Entry or file error |
| R28 | Routing Number Check Digit Error | Account problem |
| R29 | Corporate Customer Advises Not Authorized | Unauthorized or disputed debit |
| R30 | RDFI Not Participant in Check Truncation Program | Check conversion and truncation |
| R31 | Permissible Return Entry (CCD and CTX only) | Refused or permissible return |
| R32 | RDFI Non-Settlement | Settlement and participation |
| R33 | Return of XCK Entry | Check conversion and truncation |
| R34 | Limited Participation DFI | Settlement and participation |
| R35 | Return of Improper Debit Entry | Refused or permissible return |
| R36 | Return of Improper Credit Entry | Refused or permissible return |
| R37 | Source Document Presented for Payment | Check conversion and truncation |
| R38 | Stop Payment on Source Document | Check conversion and truncation |
| R39 | Improper Source Document / Source Document Presented for Payment | Check conversion and truncation |
| R40 | Return of ENR Entry by Federal Government Agency | Federal government enrollment (ENR) |
| R41 | Invalid Transaction Code | Federal government enrollment (ENR) |
| R42 | Routing Number / Check Digit Error | Federal government enrollment (ENR) |
| R43 | Invalid DFI Account Number | Federal government enrollment (ENR) |
| R44 | Invalid Individual ID Number / Identification Number | Federal government enrollment (ENR) |
| R45 | Invalid Individual Name / Company Name | Federal government enrollment (ENR) |
| R46 | Invalid Representative Payee Indicator | Federal government enrollment (ENR) |
| R47 | Duplicate Enrollment | Federal government enrollment (ENR) |
| R50 | State Law Affecting RCK Acceptance | Check conversion and truncation |
| R51 | Item Related to RCK Entry is Ineligible or RCK Entry is Improper | Check conversion and truncation |
| R52 | Stop Payment on Item Related to RCK Entry | Check conversion and truncation |
| R53 | Item and RCK Entry Presented for Payment | Check conversion and truncation |
| R61 | Misrouted Return | Dishonored return (by ODFI) |
| R62 | Return of Erroneous or Reversing Debit | Dishonored return (by ODFI) |
| R67 | Duplicate Return | Dishonored return (by ODFI) |
| R68 | Untimely Return | Dishonored return (by ODFI) |
| R69 | Field Error(s) | Dishonored return (by ODFI) |
| R70 | Permissible Return Entry Not Accepted / Return Not Requested by ODFI | Dishonored return (by ODFI) |
| R71 | Misrouted Dishonored Return | Contested dishonored return (by RDFI) |
| R72 | Untimely Dishonored Return | Contested dishonored return (by RDFI) |
| R73 | Timely Original Return | Contested dishonored return (by RDFI) |
| R74 | Corrected Return | Contested dishonored return (by RDFI) |
| R75 | Return Not a Duplicate | Contested dishonored return (by RDFI) |
| R76 | No Errors Found | Contested dishonored return (by RDFI) |
| R77 | Non-Acceptance of R62 Dishonored Return | Contested dishonored return (by RDFI) |
| R80 | IAT Entry Coding Error | International (IAT) |
| R81 | Non-Participant in IAT Program | International (IAT) |
| R82 | Invalid Foreign Receiving DFI Identification | International (IAT) |
| R83 | Foreign Receiving DFI Unable to Settle | International (IAT) |
| R84 | Entry Not Processed by Gateway | International (IAT) |
| R85 | Incorrectly Coded Outbound International Payment | International (IAT) |

Titles from Nacha's public ISO 20022 returns mapping guide (Aug 2023).

| Code | Title |
| --- | --- |
| C01 | Incorrect DFI Account Number |
| C02 | Incorrect Routing Number |
| C03 | Incorrect Routing Number and Incorrect DFI Account Number |
| C05 | Incorrect Transaction Code |
| C06 | Incorrect DFI Account Number and Incorrect Transaction Code |
| C07 | Incorrect Routing Number, Incorrect DFI Account Number, and Incorrect Transaction Code |
| C08 | Incorrect Receiving DFI Identification (IAT only) |
| C09 | Incorrect Individual Identification Number / Incorrect Receiver Identification Number |
| C13 | Addenda Format Error |
| C14 | Incorrect SEC Code for Outbound International Payment |

## Part 8 — Sources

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
