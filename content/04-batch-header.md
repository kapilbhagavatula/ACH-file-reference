# Company/Batch Header (record type 5)

A batch is a group of entries that share one Originator, one SEC code, one purpose and one intended settlement date. The Batch Header states those shared facts once, and every entry beneath it inherits them. The layout is the same for every SEC code except IAT. {PUB}

{{sample:batch_header_ppd}}

{{fields:BH}}

## When entries can share a batch

Entries go in the same batch only when **all four** match: SEC code, Effective Entry Date, Company Identification and Company Entry Description. Change any one and a new batch starts. {PUB} Receiving bank, amount and debit-versus-credit don't matter — a batch freely mixes RDFIs, and Service Class `200` lets debits and credits share a batch.

| A customer's day | SEC | Effective date | Description | Batch |
| --- | --- | --- | --- | --- |
| Payroll to 500 employees | PPD | Nov 27 | PAYROLL | 1 |
| Vendor payments | CCD | Nov 27 | INVOICE | 2 |
| One urgent vendor payment, same day | CCD | Nov 25 | INVOICE | 3 |

**Who does the grouping depends on who builds the file.** A large corporate that sends its bank a Nacha file builds its own batches; the ODFI validates them and may hold or reject them, but rarely regroups. When customers instruct payments through online banking or an API — or a consumer clicks "transfer" — the ODFI's payment system builds the batches and chooses which outbound file and Fed window each goes in, based on effective date, same-day cutoffs, risk holds and its sending schedule. Either way, the ODFI controls the files it sends to the Operator and can combine many customers' batches in one file. {REC}

## Field by field, in practice

**Service Class Code (2–4).** `220` credits only, `225` debits only, `200` mixed. It must match the Batch Control. {PUB} Many banks keep credits and debits in separate batches to apply different risk checks. {REC}

**Company Name (5–20).** The name the Receiver sees on their statement — the field names date from ACH's corporate origins, but it means *the Originator's name, whoever that is*. When a consumer moves money from their bank to their own account elsewhere, the bank usually acts as Originator for the transfer service and uses a label the consumer will recognize (`DFB XFER` for our fictional Digital First Bank), or puts the consumer's own name there. An unrecognized name is a common trigger for "I didn't authorize this" disputes. {REC}

**Company Discretionary Data (21–40).** Twenty optional characters meaningful only to the Originator and ODFI — a program code, cost center, source-system ID, or a flag for which settlement account to offset. It applies to the whole batch; RDFIs receive it but need not act on it. {PUB}

**Company Identification (41–50).** Identifies the **Originator**, not an account, and is assigned by the ODFI. {PUB} One customer can use one ID across all its accounts, or the ODFI can assign several — to separate business lines (`ACME PAYROLL` vs `ACME BILLING`), give debits and credits different limits, or tie each ID to a settlement account. Receivers and their banks commonly block or allow debits by Company ID, so a customer collecting under several IDs may need each one allowed. Many ODFIs build the ID from a leading digit plus the company's tax ID; follow your ODFI's convention. {REC}

**SEC Code (51–53).** One per batch; it decides the rulebook — authorization, return windows and the Entry Detail layout. See [SEC codes](#sec).

**Company Entry Description (54–63).** The purpose, shown on the Receiver's statement, in 10 characters. Usually the Originator's choice (`GAS BILL`, `INVOICE`), but some payments require a standard word: {PUB}

| Word | Required for |
| --- | --- |
| `PAYROLL` | PPD credits for wages, salaries and similar pay — tips, bonuses, commissions, payroll allotments to accounts like HSAs or IRAs. In the first 7 characters; the last 3 are optional (`PAYROLL 02`). Not pensions, expense reimbursements, tax refunds, dividends or vendor payments. Since March 20, 2026 |
| `PURCHASE` | Consumer debits for online purchases of physical goods (usually WEB), including recurring goods first bought online and Buy Now Pay Later installments. Not services, rent, utilities, insurance or memberships. Since March 20, 2026 |
| `ACCTVERIFY` | Micro-Entries used to validate an account |
| `REVERSAL` | Batches of reversing entries |
| `HCCLAIMPMT` | CCD Health Care EFT payments |
| `AUTOENROLL` | ENR automated enrollment batches |

ODFIs are not required to check PAYROLL and PURCHASE usage; RDFIs may use them in fraud monitoring.

> **Description vs addenda.** The Company Entry Description labels the whole batch ("these are invoice payments"); an addenda record carries the details of one payment ("this one pays invoice 2026-1188"). Ten characters can't hold an invoice number for each of 500 payments — that is why both exist. See [Addenda](#guide-07-addenda-returns).

**Company Descriptive Date (64–69).** A date for the Receiver's statement in any format (`NOV 25`); not used in processing.

**Effective Entry Date (70–75) vs Settlement Date (76–78).** The Originator sets the Effective Entry Date (YYMMDD), the banking day it wants settlement — not a weekend or Fed holiday. The sender leaves the Settlement Date blank; the ACH Operator fills it with a three-digit Julian day once it knows when settlement will actually happen. An effective date of today, submitted before a same-day deadline, makes the batch Same Day ACH. {PUB}

**Originator Status Code (79).** One character that, in the Developer Guide's words, refers to the ODFI initiating the entry — it describes the bank, not the customer. Use the value your ODFI's file specification gives. {PUB}

**Originating DFI Identification (80–87) and Batch Number (88–94).** The ODFI's 8-digit routing identifier — also the first 8 digits of every trace number in the batch — and an ascending batch number that the Batch Control repeats. A bank with several routing numbers (after a merger, say) can send one file and use different ODFI IDs in different batches.
