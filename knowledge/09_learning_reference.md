# 09 — Learning reference and Q&A

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

The original course content: 8 modules and 25 real practitioner questions with answers. Field layouts here are also in 02 (authoritative copy: data/record_layouts.json).

A field-by-field reference to the Nacha ACH file format, from the File Header to the last line of padding, with deep coverage of PPD, CCD, WEB and CIE and an overview of the SEC codes that are built differently.

Last updated: 2026-11-25

## How to use this reference

- Positions are 1-based and inclusive: "positions 4–13" means characters 4 through 13, 10 in all.
- Every record is exactly 94 characters. Numeric fields are right-justified and zero-filled; alphanumeric fields are left-justified and space-filled.
- Each module has the layout, a decoded sample, rules, and a Q&A section built from real questions.
- Anything marked "Rules Appendix Three" comes from the Nacha Operating Rules, which Nacha does not publish openly. Confirm it against the current Rules before relying on it in production.

### Updating this file

Add new material under the right module's `### Q&A` heading. Start each question with `**Q: …**`, then the answer. Change the "Last updated" date above.

## Module 1 — Foundations

A Nacha file is a fixed-width ASCII text file in which every line (a "record") is exactly 94 characters, and the first character names the record type.

### The five participants

1. **Originator** — authorizes the entry (employer, biller, business).
2. **ODFI** — Originating Depository Financial Institution: the Originator's bank, which sends the file into the network.
3. **ACH Operator** — the Federal Reserve or The Clearing House: sorts and delivers entries.
4. **RDFI** — Receiving DFI: the Receiver's bank, which posts the entry.
5. **Receiver** — the account holder being credited or debited.

A credit pushes money Originator → Receiver (payroll). A debit pulls money Receiver → Originator (a bill). The instruction always travels Originator → Receiver.

### Record types and order

| Type | Record | How many | Job |
| --- | --- | --- | --- |
| 1 | File Header | One per file | Who sent the file, to whom, when |
| 5 | Company/Batch Header | One per batch | Originator, SEC code, purpose, intended settlement date |
| 6 | Entry Detail | One per payment | Receiver's bank and account, amount, debit/credit, trace number |
| 7 | Addenda | Optional; required for some SEC codes | Extra information for the entry just before it |
| 8 | Company/Batch Control | One per batch | Counts, totals, hash for the batch |
| 9 | File Control | One per file | Counts, totals, hash for the file |
| 9999… | Padding | 0 to 9 | Fills the last block of 10 |

Every header (1, 5) has a matching control (9, 8), like opening and closing tags.

### Formatting rules

- **Numeric fields:** unsigned, right-justified, zero-filled. $25.00 in a 10-position amount = `0000002500`.
- **Alphanumeric fields:** left-justified, space-filled.
- **Code fields:** uppercase only.
- **Blocking:** the blocking factor is 10, so the total record count must be a multiple of 10; pad with lines of 94 nines. Already a multiple → no padding.

### Q&A

**Q: Are there specific rules for padding to a multiple of 10? Are the 94 characters all 1s?**

No, padding records are 94 nines (`9999…9999`), never 1s.

1. Padding goes only after the File Control record, never inside the file.
2. Every record counts toward the multiple of 10, File Header and File Control included.
3. Already at a multiple of 10 → no padding; the most ever added is 9 lines.
4. Block Count (File Control 8–13) includes padding: total lines ÷ 10. A 14-record file → 20 lines → block count `000002`.
5. Entry/Addenda Count never includes padding (only type 6 and 7 records).
6. A parser tells File Control from padding because File Control has a batch count after its leading 9 (`9000003…`); padding is 9s from position 1 to 94.

Background: the blocks of 10 come from tape processing, when 10 records formed a 940-byte block. Line endings (CR/LF after each 94-character record) and how strictly blocking is enforced on incoming files are set by each ODFI's file spec.

## Module 2 — File Header record (type 1)

One File Header opens every file and is the same for every SEC code; because its first three characters are constants, every Nacha file starts with `101`.

| # | Positions | Len | Field | Type | Req. | Meaning |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | N | Y | Always `1` |
| 2 | 2–3 | 2 | Priority Code | N | Y | Always `01` |
| 3 | 4–13 | 10 | Immediate Destination | A | Y | Blank + 9-digit routing number of the file's receiver (usually your ODFI) |
| 4 | 14–23 | 10 | Immediate Origin | A | Y | Blank + sender's routing number; many ODFIs ask for the 10-character Company ID instead |
| 5 | 24–29 | 6 | File Creation Date | N | Y | YYMMDD |
| 6 | 30–33 | 4 | File Creation Time | N | N | HHMM, 24-hour |
| 7 | 34 | 1 | File ID Modifier | A | Y | A–Z, 0–9; separates same-day files from the same origin to the same destination |
| 8 | 35–37 | 3 | Record Size | N | Y | Always `094` |
| 9 | 38–39 | 2 | Blocking Factor | N | Y | Always `10` |
| 10 | 40 | 1 | Format Code | N | Y | Always `1` |
| 11 | 41–63 | 23 | Immediate Destination Name | A | N | Receiver's name |
| 12 | 64–86 | 23 | Immediate Origin Name | A | N | Sender's name |
| 13 | 87–94 | 8 | Reference Code | A | N | Free for your own use |

### Decoded sample

```
101 12345678011234567892611242015A094101SAMPLE BANK            ACME CORP                      
```

`1` record type · `01` priority · `␠123456780` destination · `1123456789` origin (Company ID) · `261124` 24 Nov 2026 · `2015` 8:15 pm · `A` modifier · `094` · `10` · `1` · `SAMPLE BANK` · `ACME CORP` · reference blank.

### Common mistakes

- Dropping the leading blank in Immediate Destination, which shifts every later field by one.
- Reusing a File ID Modifier on the same day, which can make the file look like a duplicate.
- Writing the date as MMDDYY or YYYYMMDD instead of YYMMDD.

### Q&A

**Q: A bank with millions of customers consolidates ACH entries and sends files to the Fed all day; every entry has a different destination bank. What goes in Immediate Origin and Immediate Destination?**

Origin = the bank's own routing number; Destination = the ACH Operator's. The File Header covers one hop only, sender to the next processor, not each payment's final bank.

```
Your bank (ODFI) ──file──▶ ACH Operator (FedACH) ──new files──▶ each RDFI
```

- **Immediate Origin (14–23):** blank + the sending bank's routing number, or its processor's if a processor transmits.
- **Immediate Destination (4–13):** blank + the routing number the Fed assigns for receiving ACH files (take it from FedACH participation documents and the Fed's file specs; EPN has its own value).
- **Each payment's destination** sits in its Entry Detail RDFI field (4–12). The Operator sorts every entry by RDFI and builds new outbound files, with itself as origin and each RDFI as destination.
- **Scale:** each same-day file to the same destination needs a new File ID Modifier, so A–Z and 0–9 give 36 files per day.
- **Batch level:** the Batch Header's Originating DFI ID (80–87) and trace numbers carry the ODFI's identifier, so a bank with several routing numbers can send one file and vary the ODFI ID by batch.
- **Consolidation:** each customer (Originator) gets its own batches via the Batch Header's Company ID.

FedACH-specific values and processing windows come from the Federal Reserve's specifications, not Nacha's.

**Q: Does every bank get its own Fed routing number? What is the Immediate Destination Name? Show the headers for a bank (Digital First Bank, routing 123456789) sending 7 files a day to the Fed.**

No. The Immediate Destination is the Fed's receiving routing number, the same for every bank sending to that FedACH endpoint; each bank's own routing number goes in the Immediate Origin. The Fed's value comes from FedACH onboarding and file specs (`FFFFFFFFF` below is a placeholder).

| Field | Positions | Value |
| --- | --- | --- |
| Immediate Destination | 4–13 | `␠FFFFFFFFF` (Fed's routing number) |
| Immediate Origin | 14–23 | `␠123456789` |
| Immediate Destination Name | 41–63 | `FEDERAL RESERVE BANK` (optional; use the Fed spec's value if it names one) |
| Immediate Origin Name | 64–86 | `DIGITAL FIRST BANK` |

```
101 FFFFFFFFF 1234567892611250200A094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00001
101 FFFFFFFFF 1234567892611250600B094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00002
101 FFFFFFFFF 1234567892611250930C094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00003
101 FFFFFFFFF 1234567892611251200D094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00004
101 FFFFFFFFF 1234567892611251430E094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00005
101 FFFFFFFFF 1234567892611251700F094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00006
101 FFFFFFFFF 1234567892611252100G094101FEDERAL RESERVE BANK   DIGITAL FIRST BANK     DFB00007
```

- Only the creation time (30–33), File ID Modifier (34) and optional Reference Code (87–94) change. The modifier makes each file unique; 29 values remain for the day.
- `123456789` fails the routing check-digit test (the 3-7-1 weighting gives 0, not 9); a real routing number always passes. Covered in Module 4.

**Q: Routing to the Fed (not TCH), what is the Fed's routing number? Why the spaces between the two names? What is the Reference Code?**

- **Fed routing number:** no single public value was found. The Fed's guide says the Immediate Destination holds the ABA of a Federal Reserve Bank and the Immediate Origin the ABA of the sending DFI ([Fed On-us Inclusion Interface Guide](https://www.frbservices.org/financial-services/ach/fedpayments-reporter/on-us-inclusion-interface-guide.html)). The exact number comes from the bank's FedACH setup; ask ACH operations rather than guessing.
- **Fed duplicate check:** the Fed has used five criteria — Immediate Origin, File Creation Date, File Creation Time, File ID Modifier, Immediate Destination ([FedACH Modernization webinar](https://www.frbservices.org/wp-content/uploads/fedach-platform-modernization-webinar.pdf)).
- **Alternate Access:** a Sending Point may put the originating bank's routing number in Immediate Origin, with the file specific to that one routing number ([FedACH Participation Agreement Instructions](https://frbservices.org/binaries/content/assets/crsocms/forms/ach/agree-instructions-revised.pdf)).
- **Spaces:** alphanumeric fields are left-justified and space-padded to their fixed length. Each name field is 23 characters: `FEDERAL RESERVE BANK` + 3 spaces (41–63), `DIGITAL FIRST BANK` + 5 spaces (64–86). Longer names are cut at 23.
- **Reference Code (87–94):** 8 optional characters reserved for the sender's own business use, e.g. an internal file sequence number; not used for routing. Blank if unused.

The Fed sources above are outside Nacha; they cover FedACH-specific practice that Nacha does not publish.

**Q: Typically, what do banks use as the Federal Reserve Bank's routing number?**

The Fed's public material gives no single FedACH destination value; the field holds the ABA of a Federal Reserve Bank, confirmed in the bank's FedACH setup and kept in its file-build configuration.

- Each Reserve Bank office has its own routing number. Example only: the Fed's Check 21 guide names FRB Atlanta 0610-0014-6 as the destination for **check image** files, not ACH ([Check 21 Special Sort Options Guide](https://www.frbservices.org/wp-content/uploads/check21-special-sort-options-guide.pdf)).
- **Correction to the duplicate-check note above:** the modernized FedACH platform was set to add Total debit amount and Total credit amount and drop one of the five older criteria ([FedACH Modernization webinar](https://www.frbservices.org/wp-content/uploads/fedach-platform-modernization-webinar.pdf)). The File ID Modifier stays, so a new modifier per file still applies.

> **Key point:** the Federal Reserve routing number used in Immediate Destination has to be confirmed through the bank's own arrangement and integration with the Fed. It is set by the agreement between the bank and the Fed for processing ACH, so there is no single universal value to hard-code. Confirm it from the bank's FedACH setup, its ACH operations team, or a current production file (positions 4–13 of the File Header).

## Module 3 — Company/Batch Header record (type 5)

Every entry belongs to a batch, and the Batch Header states what all its entries share: Originator, SEC code, purpose and intended settlement date. The layout is the same for every SEC code except IAT.

| # | Positions | Len | Field | Type | Req. | Meaning |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | N | Y | Always `5` |
| 2 | 2–4 | 3 | Service Class Code | N | Y | `200` mixed, `220` credits only, `225` debits only; must match the Batch Control |
| 3 | 5–20 | 16 | Company Name | A | Y | Originator's name as the Receiver knows it; shows on statements |
| 4 | 21–40 | 20 | Company Discretionary Data | A | N | Codes for the Originator/ODFI's own handling |
| 5 | 41–50 | 10 | Company Identification | A | Y | Originator ID assigned by the ODFI, often `1` + tax ID; must match the Batch Control |
| 6 | 51–53 | 3 | Standard Entry Class Code | A | Y | PPD, CCD, WEB, CIE… one per batch |
| 7 | 54–63 | 10 | Company Entry Description | A | Y | Purpose shown to the Receiver; some uses require a standard word |
| 8 | 64–69 | 6 | Company Descriptive Date | A | N | Statement date in any format (`NOV 25`); not used in processing |
| 9 | 70–75 | 6 | Effective Entry Date | N | Y | YYMMDD banking day the Originator wants settlement |
| 10 | 76–78 | 3 | Settlement Date (Julian) | N | — | Leave blank; inserted by the ACH Operator |
| 11 | 79 | 1 | Originator Status Code | A | Y | `1` = ODFI is a depository institution bound by the Nacha Rules |
| 12 | 80–87 | 8 | Originating DFI Identification | N | Y | First 8 digits of the ODFI routing number; first 8 of every trace number |
| 13 | 88–94 | 7 | Batch Number | N | Y | Ascending within the file; repeated in the Batch Control |

### Decoded sample

```
5220ACME CORP                           1123456789PPDPAYROLL   NOV 25261125   1123456780000001
```

`5` · `220` credits only · `ACME CORP` · discretionary blank · `1123456789` Company ID · `PPD` · `PAYROLL` · `NOV 25` · `261125` effective date · settlement blank · `1` · `12345678` ODFI · `0000001` batch 1.

### When a new batch is needed

Entries share a batch only when SEC code, Effective Entry Date, Company ID and Company Entry Description all match. Change any one → new batch.

### Required Company Entry Descriptions

| Value | Required when |
| --- | --- |
| `PAYROLL` | PPD credits paying wages, salaries, tips, bonuses, commissions, payroll allotments (HSA, IRA). Leftmost 7 characters; last 3 optional (`PAYROLL 02`). Since March 20, 2026 |
| `PURCHASE` | Consumer debits for online purchases of physical goods, usually WEB; includes subscriptions first authorized online and BNPL installments. Not services, rent, utilities, insurance, gyms. Since March 20, 2026 |
| `ACCTVERIFY` | Micro-Entry batches for account validation |
| `REVERSAL` | Batches of reversing entries |
| `HCCLAIMPMT` | CCD Health Care EFT Transactions |
| `AUTOENROLL` | ENR automated enrollment batches |

ODFIs are not required to verify PAYROLL/PURCHASE; RDFIs may use them for fraud monitoring.

### Effective Entry Date vs Settlement Date

The Originator sets the Effective Entry Date (a valid ACH processing day, no weekends or Fed holidays). The ACH Operator fills the Julian Settlement Date. An effective date of today, submitted before the ODFI's same-day cutoff, makes the batch Same Day ACH: $1,000,000 maximum per entry, IAT not eligible.

### Q&A

**Q: Why is it called "Company Name" when an individual sends money to their own external account?**

The field names date from ACH's corporate origins; the field means the Originator's name, whoever the Originator is — "known and recognized by the Receiver" ([Nacha developer guide](https://achdevguide.nacha.org/ach-file-details)). For a consumer's own-account transfer, banks either act as Originator and use a recognizable label (e.g. `DFB XFER` for the fictional Digital First Bank) or put the consumer's name there. Test: will the statement reader recognize it? For person-to-person WEB credits, the entry's Individual Identification Number must carry the consumer originator's name.

**Q: What is Company Discretionary Data (21–40)?**

20 optional characters with codes meaningful only to the Originator and ODFI, for special handling of all entries in the batch. Examples: client or program code, cost center, source-system ID, a flag for which settlement account to offset. RDFIs receive it but need not act on it.

**Q: Does each of a customer's accounts need its own Company Identification?**

No. The Company ID identifies the Originator, not an account, and is assigned by the ODFI.

| Choice | Why banks pick it |
| --- | --- |
| One ID per customer | Simple; every batch looks like the same company |
| Several IDs per customer | Separate business lines, separate debit/credit limits or approvals, or tie each ID to a settlement account |

- Receivers and RDFIs block or allow debits by Company ID, so several debit IDs may each need allowing.
- "1 + tax ID" is a convention: the leading `1` means an IRS Employer ID number. Other leading characters are defined in Rules Appendix Three (not checked against a public Nacha page).
- Consumers have no business tax ID, one reason banks originate consumer transfers under the bank's own Company ID.

**Q: Can one customer's many ACH payments in a day go in one batch, and who decides the batch and file?**

Only if they share SEC code, Effective Entry Date, Company ID and Company Entry Description ([Nacha developer guide](https://achdevguide.nacha.org/ach-file-overview)); Service Class `200` lets debits and credits mix.

| Payment | SEC | Effective date | Description | Batch |
| --- | --- | --- | --- | --- |
| Payroll to 500 employees | PPD | Nov 27 | PAYROLL | 1 |
| Vendor payments | CCD | Nov 27 | INVOICE | 2 |
| Same-day vendor payment | CCD | Nov 25 | INVOICE | 3 |

- **Customer sends a Nacha file** (large corporates): the customer's software builds batches; the ODFI checks, may reject or hold, rarely regroups.
- **Customer uses online banking/API, or a consumer clicks "transfer"**: the ODFI's payment system builds batches and picks the outgoing file and Fed window (effective date, same-day cutoffs, risk holds, sending schedule).
- Either way the ODFI controls the files it sends to the Fed and can combine many customers' batches in one file.

**Q: What's the difference between the Company Entry Description and the addenda (record 7)? Don't they mean the same thing? Examples of each?**

The description is the label on the envelope for the whole batch; the addenda is the note inside for one payment.

|  | Company Entry Description | Addenda (type 7) |
| --- | --- | --- |
| Where | Batch Header 54–63 | Own record after one entry |
| Applies to | Every entry in the batch | One entry |
| Size | 10 characters | 80 characters (4–83) |
| Required? | Yes, every batch | Optional for PPD, CCD, WEB, CIE (0 or 1) |
| Answers | What kind of payment? | What exactly is this payment for? |
| Read by | Receiver's statement, RDFIs, fraud systems | Receiver's accounting / reconciliation |
| Format | Free text, or a required word | Free text, or a standard format (X12, TXP…) |

- **Description examples:** Nacha's own — Gas bill, Reg. Salary, ins. prem., Soc. Sec., DTC, Trade Pay, PURCHASE; also RENT, DIVIDEND, REFUND, LOAN PMT, INVOICE. Required: PAYROLL, PURCHASE, REVERSAL, ACCTVERIFY, HCCLAIMPMT, AUTOENROLL.
- **Addenda examples:** B2B invoice remittance (`RMR*IV*2026-1188**12500.00\`); TXP tax payments (a convention set by each taxing agency, not an SEC code); child support case details; X12 835 TRN for HCCLAIMPMT; consumer policy, loan or utility account numbers, pay periods, order numbers.

```
5225 … CCD INVOICE  …              ← all entries: invoice payments
6 27 … NORTHWIND SUPPLY LLC …1     ← entry 1, addenda follows
7 05 RMR*IV*2026-1188**12500.00\   ← pays invoice 2026-1188
6 27 … CONTOSO PARTS INC   …1      ← entry 2
7 05 RMR*IV*2026-1202**840.00\     ← pays invoice 2026-1202
```

**Q: What is the Originator Status Code?**

A one-character code (Batch Header 79) describing the ODFI, not the customer.

| Code | Meaning |
| --- | --- |
| `1` | ODFI is a depository institution that has agreed to the Nacha Rules (almost every batch) |
| `2` | ODFI is a federal government agency not subject to the Nacha Rules |
| `0` | ADV files created by an ACH Operator |

Values from Rules Appendix Three; confirm against the current Rules. A commercial bank always sends `1`.

**Q: If every trace number starts with the same 8-digit ODFI ID, how do entries in different batches stay unique (e.g., the 4th entry of batch 1 vs batch 2)?**

The last 7 digits are a running sequence that continues across batches; it does not restart per batch. Trace numbers are ODFI-assigned, ascending, unique per entry.

```
Batch 1                         Batch 2
entry 1 → 12345678 0000001     entry 1 → 12345678 0000005
entry 2 → 12345678 0000002     entry 2 → 12345678 0000006
entry 3 → 12345678 0000003     entry 3 → 12345678 0000007
entry 4 → 12345678 0000004     entry 4 → 12345678 0000008
```

- Returns and NOCs point back by original trace number, so duplicates would make matching ambiguous.
- 7 digits = 9,999,999 entries per ODFI ID. High-volume banks reset daily (matching on trace + date) or spread volume across routing numbers; the exact uniqueness scope is in Rules Appendix Three.

**Q: With ODFI ID 12345678, is batch 1's 4th entry `123456780000004` and batch 2's 4th entry `123456780000008`?**

Yes, when the counter starts at 1 for the file.

- Addenda do not use up a sequence number: they repeat the last 7 digits of their entry's trace number in positions 88–94.
- With a day-long counter the start may be higher (third file of the day: `…0004501`, `…0004504`, `…0004508`); every number is still unique and ascending.

## Module 4 — Entry Detail record (type 6)

The Entry Detail record is the payment itself: one per debit or credit. The layout below is PPD/CCD; WEB and CIE change three fields (Module 5). Positions 1–39 and 79–94 are the same for almost every SEC code.

| # | Positions | Len | Field | Type | Req. | Meaning |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | N | Y | Always `6` |
| 2 | 2–3 | 2 | Transaction Code | N | Y | Account type + credit/debit + live/prenote |
| 3 | 4–11 | 8 | Receiving DFI Identification | N | Y | First 8 digits of the RDFI routing number; summed into the entry hash |
| 4 | 12 | 1 | Check Digit | N | Y | 9th digit of the RDFI routing number |
| 5 | 13–29 | 17 | DFI Account Number | A | Y | Receiver's account number, left-justified |
| 6 | 30–39 | 10 | Amount | N | Y | Cents, no decimal point; zero for prenotes |
| 7 | 40–54 | 15 | Individual ID Number (PPD) / Identification Number (CCD) | A | N | Originator's reference for the Receiver |
| 8 | 55–76 | 22 | Individual Name (PPD) / Receiving Company Name (CCD) | A | Y | Receiver's name |
| 9 | 77–78 | 2 | Discretionary Data | A | N | ODFI/Originator codes |
| 10 | 79 | 1 | Addenda Record Indicator | N | Y | `0` none, `1` addenda follows |
| 11 | 80–94 | 15 | Trace Number | N | Y | ODFI 8-digit ID + 7-digit sequence |

### Decoded sample

```
6220910000194433221100       0000245050EMP0042        MARIA GARCIA            0123456780000001
```

`6` · `22` checking credit · `09100001` RDFI · `9` check digit · `4433221100` account · `0000245050` = $2,450.50 · `EMP0042` · `MARIA GARCIA` · discretionary blank · `0` no addenda · `123456780000001` trace.

### Transaction codes (positions 2–3)

| Purpose | Checking | Savings | GL | Loan |
| --- | --- | --- | --- | --- |
| Return/NOC on a credit | 21 | 31 | 41 | 51 |
| Credit (live) | 22 | 32 | 42 | 52 |
| Prenote, credit | 23 | 33 | 43 | 53 |
| Zero-dollar credit with remittance | 24 | 34 | 44 | 54 |
| Loan debit (reversals only) | — | — | — | 55 |
| Return/NOC on a debit | 26 | 36 | 46 | 56 |
| Debit (live) | 27 | 37 | 47 | — |
| Prenote, debit | 28 | 38 | 48 | — |
| Zero-dollar debit with remittance | 29 | 39 | 49 | — |

First digit = account type; second digit 1–4 = credit side, 5–9 = debit side. Full list: Rules Appendix Three.

### Routing number and check digit

The 9-digit routing number splits across fields 3 and 4. Check digit: multiply the first 8 digits by 3, 7, 1, 3, 7, 1, 3, 7, add them, and the check digit is what brings the sum up to the next multiple of 10.

| Digit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Weight | 3 | 7 | 1 | 3 | 7 | 1 | 3 | 7 |  |
| Product | 3 | 14 | 3 | 12 | 35 | 6 | 21 | 56 | 150 |

150 is already a multiple of 10, so the check digit for `12345678` is `0` (valid: `123456780`; `123456789` fails).

### Trace numbers

ODFI's 8-digit ID + 7-digit sequence; unique, ascending within the batch, continuing across batches (see Module 3 Q&A).

### Prenotes

Zero-dollar entries (23, 28, 33, 38…) that test routing and account numbers. Nacha guidance: send at least three banking days before the first live entry, and again when the account or bank changes.

### Q&A

**Q: If the DFI Account Number is zero-filled to 17 characters, why is it called left-justified? Shouldn't it be right-justified?**

It is not zero-filled. The account number is alphanumeric, so it is left-justified and space-filled on the right; zero-fill on the left is only for numeric fields such as Amount.

```
Account 4433221100 in positions 13–29:
Correct:  4433221100·······   (7 trailing spaces)
Wrong:    00000004433221100   (zero-filled as if numeric)
```

- Leading zeros can change the account number; adding them risks R03/R04 returns or an NOC.
- The field can hold letters and hyphens, which is why it is alphanumeric.
- Rule: the account number exactly as the RDFI issued it (real leading zeros included), from position 13, rest spaces. Some RDFIs ignore extra zeros or spaces, but don't rely on it.

| Field type | Examples | Fill |
| --- | --- | --- |
| Numeric | Amount, Entry Hash, counts, Batch Number | Right-justified, zeros on the left |
| Alphanumeric | Account number, names, Company ID, descriptions | Left-justified, spaces on the right |

**Q: How do I format a 4-digit account number like 1234?**

`1234` at position 13, then 13 spaces through position 29.

```
6220910000191234·············0000245050EMP0042········MARIA·GARCIA············0123456780000001
```

The record stays 94 characters and Amount still starts at 30; padding keeps every later field in place. Not `00000000000001234`, which may not match the RDFI's account.

## Module 5 — PPD, CCD, WEB and CIE

The SEC code (Batch Header 51–53) tells every bank what kind of payment the batch holds — consumer or business, how it was authorized, and which rules and return windows apply. These four share one record skeleton; the layout differences are small but matter.

|  | PPD | CCD | WEB | CIE |
| --- | --- | --- | --- | --- |
| Name | Prearranged Payment and Deposit | Corporate Credit or Debit | Internet-Initiated/Mobile Entry | Customer Initiated Entry |
| Receiver | Consumer account | Business account | Consumer account | Biller (non-consumer) |
| Direction | Credit or debit | Credit or debit | Debits; credits only person-to-person | Credit only |
| Authorization | Credits: may be oral/non-written; debits: written and signed or similarly authenticated | Agreement between Originator and Receiver | Debits: authorized online or on mobile; P2P credits: no Receiver authorization | Started by the consumer through a bill-payment provider |
| Typical use | Payroll, recurring bill debits | Vendor payments, B2B collections, cash concentration | E-commerce, online bill debits, P2P apps | Paying a utility via bank bill pay |
| Addenda | 0 or 1 (05) | 0 or 1 (05), "CCD+" | 0 or 1 (05) | 0 or 1 (05) |
| Layout quirk | Baseline | 40–54 Identification Number; 55–76 Receiving Company Name | 77–78 Payment Type Code | Name 40–54 (15) and ID 55–76 (22) swap |

Authorization detail comes from the Nacha Rules; confirm wording against the current Rules.

### PPD

Consumer credits (payroll, pensions, refunds) and pre-authorized consumer debits (insurance premiums, mortgage payments). Field 7 (40–54) Individual ID Number; field 8 (55–76) Individual Name. Wage credits use `PAYROLL`.

### CCD

Business-to-business. Same positions as PPD; field 7 = Identification Number, field 8 = Receiving Company Name. One 05 addenda carries remittance ("CCD+"), e.g. an X12 RMR segment or the TXP tax convention. Health Care EFT uses `HCCLAIMPMT`, addenda indicator `1` (except prenotes) and the X12 835 TRN segment. Unauthorized-debit claims by a business use R29 within 2 banking days.

### WEB

| # | Positions | Len | Field | Meaning |
| --- | --- | --- | --- | --- |
| 1–6 | 1–39 |  | Same as PPD |  |
| 7 | 40–54 | 15 | Individual Identification Number | Optional on debits; on P2P credits, the sending consumer's name |
| 8 | 55–76 | 22 | Individual Name | Receiver's name |
| 9 | 77–78 | 2 | Payment Type Code | `R` recurring, `S` single |
| 10 | 79 | 1 | Addenda Record Indicator | `0` or `1` |
| 11 | 80–94 | 15 | Trace Number |  |

WEB debits need online/mobile authorization and a commercially reasonable fraud-detection system that validates the account on first use. WEB credits are only for person-to-person transfers. Online purchases of physical goods use `PURCHASE`. Nacha's developer guide notes that since Sept 17, 2021 the Payment Type Code may also carry Originator-defined codes; check the ODFI spec.

```
6270440000407700112233       0000008999ORD558812      PRIYA SHAH            S 0123456780000004
```

`27` checking debit · `04400004` + `0` · `7700112233` · $89.99 · `ORD558812` · `PRIYA SHAH` · `S` single · `0` · trace.

### CIE

| # | Positions | Len | Field | Meaning |
| --- | --- | --- | --- | --- |
| 1–6 | 1–39 |  | Same as PPD |  |
| 7 | 40–54 | 15 | Individual Name | The consumer paying the bill (only 15 characters) |
| 8 | 55–76 | 22 | Individual Identification Number | The consumer's ID with the biller, e.g. account number on the bill |
| 9 | 77–78 | 2 | Discretionary Data |  |
| 10 | 79 | 1 | Addenda Record Indicator | `0` or `1` |
| 11 | 80–94 | 15 | Trace Number |  |

The consumer starts the payment through a bill-payment provider; the entry is always a credit to the biller. The 22-character ID is how the biller applies the payment. MTE uses the same swap.

```
5220BILLPAY SVC                         1987654321CIEBILL PMT        261125   1123456780000001
6220610000521000200030       0000015475SHAH PRIYA     4417-0098-2231          0123456780000001
```

Batch: `220` credits · `BILLPAY SVC` · `CIE` · `BILL PMT`. Entry: `22` · `06100005` + `2` · biller account `1000200030` · $154.75 · `SHAH PRIYA` (40–54) · `4417-0098-2231` (55–76).

### Q&A

**Q: WEB and CIE are both consumer-initiated. How do you tell them apart?**

They run in opposite directions: WEB debits pull from the consumer; CIE pushes from the consumer to a biller. Ask who pushes the money and who receives the entry.

|  | WEB debit | WEB credit (P2P) | CIE |
| --- | --- | --- | --- |
| Consumer action | Lets a merchant/biller pull from their account | Tells an app to push money to a person | Tells their bank's bill pay to push money to a biller |
| Originator | Merchant or biller | P2P provider, for the consumer | Consumer, through the bill-pay provider |
| Receiver | The consumer | Another consumer | The biller (business) |
| Entry | Debit | Credit | Credit |
| ODFI | Merchant's bank | P2P provider's bank | Consumer's bank / bill-pay provider |
| Name/ID layout | PPD-style + Payment Type Code | PPD-style; 40–54 = sending consumer | Swapped: name 40–54, biller account no. 55–76 |

```
Electric bill on the UTILITY's website → utility debits you      = WEB debit
Electric bill from YOUR bank's bill pay → bank credits utility   = CIE
```

- **Risk:** WEB debits can be returned as unauthorized (R10, up to 60 days), so the merchant must validate accounts and screen for fraud; CIE is a consumer-started push, so disputes go through the bill-pay provider.
- **Formatting:** a biller expects the consumer's account number in CIE 55–76; the PPD/WEB layout puts it in the wrong place.
- **Test:** pulled from a consumer → WEB debit; pushed to a business owed via bill pay → CIE; pushed to another person → WEB credit.

**Q: Is CIE only for bill payments?**

In practice, yes. Nacha's developer guide defines CIE as a credit initiated by a consumer through a bill payment service provider to pay bills. The Rules' definition is slightly broader — a consumer-initiated credit to a non-consumer (business) account — which in practice means bill payments.

| Not CIE | Use instead |
| --- | --- |
| Consumer sends money to another person | WEB credit (P2P) |
| Business or biller pulls from a consumer | WEB, PPD or TEL debit, by how it was authorized |
| Business pays a business | CCD or CTX |
| Bill pay mails a paper check to a biller that can't take ACH | Not ACH |

The Receiver must be a business; a person as payee is never CIE.

**Q: A person adds a business as a payee and sends it money as a regular ACH, not through bill pay. Which SEC code?**

Most likely CIE: the Rules define it by who pays whom (a consumer-initiated credit to a non-consumer account), not by the product being labelled "bill pay." Confirm this edge case against the current Rules with compliance; Nacha's public pages don't address it directly.

| Code | Why not |
| --- | --- |
| WEB credit | Person-to-person only; this Receiver is a business |
| PPD | Receiver must be a consumer |
| CCD | Business-to-business under an agreement; a consumer isn't the usual Originator |

- **Catch:** a routing and account number don't reveal the account type. A sole trader on a personal account is a consumer Receiver (closer to a WEB P2P credit); a business account → CIE.
- **Product design:** banks ask "business or person?" when the payee is added and set the SEC code from the answer.
- **If CIE:** consumer's name in 40–54 (15); consumer's reference with the business (account/invoice number) in 55–76. Ask for it when the payee is added.

**Q: Are "credit" and "debit" from the Receiver's perspective? From the Originator's side it's reversed. What is the Nacha standard?**

Yes: Nacha's debit and credit describe the Receiver's account. A credit puts money into the Receiver's account; a debit takes money out. The transaction code's account type is the Receiver's account (`22` = credit the Receiver's checking).

| Entry | Receiver's account | Originator's account (ODFI offset) | Example |
| --- | --- | --- | --- |
| Credit (22) | + in | − out | Payroll: employer pays, employee credited |
| Debit (27) | − out | + in | Utility collects from a customer |

- A payroll file is a "credit file" though the employer's money goes out; the name follows the Receiver's side.
- Unbalanced file: the ODFI books the Originator's offset internally. Balanced file: the offset is an extra entry, e.g. a debit (27) to the employer's own account, where the employer is the Receiver (Module 7).
- Batch and File Control debit/credit totals follow the same convention.

## Module 6 — Addenda, returns and NOCs

An addenda (type 7) follows its entry and carries more about it; the entry flags it with `1` in position 79. For PPD, CCD, WEB and CIE the type is `05` and at most one is allowed per entry. Returns (`99`) and NOCs (`98`) reuse the type 7 record to travel back to the ODFI.

### Addenda type 05

| # | Positions | Len | Field | Type | Req. | Meaning |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | N | Y | Always `7` |
| 2 | 2–3 | 2 | Addenda Type Code | N | Y | `05` |
| 3 | 4–83 | 80 | Payment Related Information | A | N | Free text or a standard format (X12, TXP, 835 TRN) |
| 4 | 84–87 | 4 | Addenda Sequence Number | N | Y | `0001` for the single addenda |
| 5 | 88–94 | 7 | Entry Detail Sequence Number | N | Y | Last 7 digits of the entry's trace number |

```
705PAY PERIOD 11/08-11/21 NET PAY                                                  00010000002
```

### Addenda type codes

| Type | Used for |
| --- | --- |
| 02 | Card entries: POS, SHR, MTE |
| 05 | Payment information: PPD, CCD, WEB, CIE, CTX… |
| 10–18 | IAT (10–16 mandatory) |
| 98 | Notification of Change (SEC code COR) |
| 99 | Returns, dishonored and contested dishonored returns |

### Returns

A return keeps the original SEC code, uses a return transaction code (21, 26, 31, 36…) and adds a 99 addenda. The RDFI now sends: the entry's RDFI field holds the original ODFI, and the trace number is the RDFI's own.

| # | Positions | Len | Field | Meaning |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | `7` |
| 2 | 2–3 | 2 | Addenda Type Code | `99` |
| 3 | 4–6 | 3 | Return Reason Code | R01, R02… |
| 4 | 7–21 | 15 | Original Entry Trace Number | Trace of the entry being returned |
| 5 | 22–27 | 6 | Date of Death | YYMMDD, only R14/R15 |
| 6 | 28–35 | 8 | Original Receiving DFI Identification | RDFI of the original entry |
| 7 | 36–79 | 44 | Addenda Information | RDFI free text |
| 8 | 80–94 | 15 | Trace Number | Same as the return entry's trace |

```
6261234567807700112233       0000008999ORD558812      PRIYA SHAH            S 1044000040000001
799R01123456780000004      04400004                                            044000040000001
```

The WEB debit from the sample file comes back: `26` return of a checking debit · to ODFI `12345678` + `0` · same account and amount · addenda `R01` insufficient funds · original trace `123456780000004` · original RDFI `04400004` · RDFI's trace `044000040000001`.

| Code | Meaning | Window |
| --- | --- | --- |
| R01 | Insufficient funds | 2 banking days |
| R02 | Account closed | 2 banking days |
| R03 | No account / unable to locate | 2 banking days |
| R04 | Invalid account number structure | 2 banking days |
| R05 | Unauthorized consumer debit using a corporate SEC code | 60 calendar days |
| R07 | Authorization revoked | 60 calendar days |
| R10 | Customer advises not authorized | 60 calendar days |
| R29 | Corporate customer advises not authorized | 2 banking days |

2 banking days = available to the ODFI by opening of business on the second banking day after settlement.

### Notifications of Change (NOC)

An NOC means "this posted; fix your data for next time." SEC code `COR`, amount zero, a 98 addenda.

| # | Positions | Len | Field | Meaning |
| --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | `7` |
| 2 | 2–3 | 2 | Addenda Type Code | `98` |
| 3 | 4–6 | 3 | Change Code | C01, C02, C03, C05… |
| 4 | 7–21 | 15 | Original Entry Trace Number |  |
| 5 | 22–27 | 6 | Reserved | Blanks |
| 6 | 28–35 | 8 | Original Receiving DFI Identification |  |
| 7 | 36–64 | 29 | Corrected Data | The right value |
| 8 | 65–79 | 15 | Reserved | Blanks |
| 9 | 80–94 | 15 | Trace Number |  |

```
6261234567807700112233       0000000000ORD558812      PRIYA SHAH            S 1044000040000002
798C01123456780000004      044000047700112234                                  044000040000002
```

`C01` incorrect account number · corrected account `7700112234`. Other change codes: C02 routing number, C03 routing and account, C05 transaction code.

Return and NOC field positions follow Rules Appendix Three; confirm against the current Rules.

### Q&A

**Q: Does record 7 carry information about record 5 or record 6?**

Record 6, always: an addenda belongs to the one entry directly above it, never to the batch.

```
5 … Batch Header           ← batch-level info (Company Entry Description, Discretionary Data)
6 … entry A  (79 = 1)
7 … addenda for entry A    ← 88–94 = last 7 of entry A's trace
6 … entry B  (79 = 0)
6 … entry C  (79 = 1)
7 … addenda for entry C
8 … Batch Control
```

Linked three ways: it sits directly under the entry, the entry's position 79 is `1`, and 88–94 repeat the entry's trace sequence. Batch-wide information goes in the Batch Header; there is no batch-level addenda.

**Q: What does the Addenda Type Code mean?**

Positions 2–3 of a type 7 record: a two-digit label for what kind of addenda it is, and so how to read positions 4–94, which differ completely by type.

```
705 PAY PERIOD 11/08-11/21 NET PAY …     → 05: free payment info
799 R01 123456780000004 … 04400004 …     → 99: structured return
798 C01 123456780000004 … 7700112234 …   → 98: structured NOC
```

| Code | Kind | What follows in 4–94 |
| --- | --- | --- |
| `02` | Card (POS, SHR, MTE) | Terminal ID, location, card details |
| `05` | Payment information | 80 characters, free text or X12/TXP |
| `10`–`18` | IAT | One layout per number |
| `98` | NOC | Change code, original trace, corrected data |
| `99` | Return | Reason, original trace, original RDFI |

Record type `7` says "addenda"; the type code says which form. Outgoing PPD, CCD, WEB and CIE entries may carry only `05`; `98`/`99` appear only on NOCs and returns.

**Q: As an ODFI, how do I send returns and NOCs?**

An ODFI mostly receives returns and NOCs on the entries it originated; the RDFI sends them. A bank sends them in three roles:

| Role | Sends | When |
| --- | --- | --- |
| As an RDFI | Returns (99) and NOCs (98, SEC code COR) | Incoming entries it can't post or whose data is wrong |
| As ODFI, answering a bad return | Dishonored returns (99; R61, R67–R70) | Return was late, duplicated, misrouted or had errors |
| As ODFI, answering a bad NOC | Refused NOCs (98; C61–C69) | Wrong or incomplete correction data |

An ODFI that sent an entry in error sends a `REVERSAL` or asks the RDFI to return it with R06 (returned at ODFI's request).

**Building a return (as RDFI):**

```
1  File Header   Origin = your RTN, Destination = the Fed
5  Batch Header  SEC, Company Name, Company ID, Entry Description COPIED from original;
                 Originating DFI ID (80–87) = your bank
6  Return entry  27→26, 22→21, 37→36…; RDFI field (4–12) = ORIGINAL ODFI;
                 same account, amount, name; addenda indicator 1; YOUR new trace
7  Addenda 99    reason · ORIGINAL trace · original RDFI (you) · your trace
8 / 9            controls as usual
```

Group returns into batches by the original batch's details so each stays under its Originator.

**Building an NOC:** same structure, with SEC code `COR` (company details still copied), amount `0000000000`, and a 98 addenda holding the change code and corrected data (36–64).

**Timing:** most returns reach the ODFI by opening of business on the 2nd banking day after settlement; consumer unauthorized returns (R05, R07, R10…) get 60 calendar days. NOCs generally within 2 banking days of the original settlement date. Dishonored returns have a short ODFI window (check the Rules).

In practice the ACH platform's exception queue generates these from the original entry once an operator picks a code, keeping copied fields exact. Layouts: Rules Appendix Three; reason, change, dishonor and refused-NOC codes: Appendix Four — confirm against the current Rules.

**Q: As the RDFI, how do I return a bad entry — e.g. a credit for an account number I can't locate?**

Worked example: Digital First Bank (RDFI, `123456780`) receives an ACME payroll credit for an account it doesn't have.

```
Incoming: 6221234567809999000011       0000245050EMP0042        MARIA GARCIA            0091000010000057
```

**1. Pick the code**

| Situation | Code |
| --- | --- |
| Valid-looking number but no such account / doesn't match name | R03 |
| Number can't be valid (length, check digit) | R04 |
| Account existed but closed | R02 |

**2. Build the return**

```
5220ACME CORP                           1123456789PPDPAYROLL   NOV 25261127   1123456780000001
6210910000199999000011       0000245050EMP0042        MARIA GARCIA            1123456780000001
799R03091000010000057      12345678                                            123456780000001
```

- Batch Header: company name, ID, SEC, description, descriptive date copied from the original; new effective date; Originating DFI ID = `12345678` (you).

| Field | Original | Return |
| --- | --- | --- |
| Transaction code | `22` | `21` |
| RDFI (4–12) | `12345678`+`0` (you) | `09100001`+`9` (ACME's bank) |
| Account, amount, ID, name | as received | unchanged |
| Addenda indicator | `0` | `1` |
| Trace | `091000010000057` | `123456780000001` (yours) |

- Addenda 99: `R03` · original trace `091000010000057` · original RDFI `12345678` · your trace.

**3. Timing:** credit settled Wed Nov 25; Thu Nov 26 is Thanksgiving; Fri 27 = banking day 1, Mon 30 = day 2. The return must reach the ODFI by opening of business Mon Nov 30; effective date `261127` sends it Friday.

**4. Money and follow-up:** settlement reverses the funds (debits your Fed account, credits ACME's bank). Hold funds in suspense, not a customer account, while deciding. The ODFI matches the return by original trace and ACME fixes the details. If you know the right account, post it and send an NOC (C01) instead of returning. ACH platforms build returns from the original entry once an operator picks the code.

**Q: Do returns go in the file I create as ODFI, and does each return need its own batch?**

Not one batch per return: returns are grouped by the original batch they came from, and kept apart from your own forward payments.

- **File:** a Nacha file can mix any batches, so returns may sit with forward entries; many banks send dedicated return files for cleaner operations and cutoffs. Whether the bank's Fed setup expects separate files is a FedACH configuration question.
- **Batches:** a return batch copies the original batch header (Company Name, Company ID, SEC, description). Same original batch → one return batch; different original batches → separate return batches; never mixed with forward payments.

| Return | Original batch | Return batch |
| --- | --- | --- |
| R03, Maria Garcia credit | ACME CORP · PPD · PAYROLL | A |
| R02, James Okafor credit | ACME CORP · PPD · PAYROLL | A |
| R01, Priya Shah debit | SHOE STORE · WEB · PURCHASE | B |
| R10, utility debit | CITY GAS · PPD · GAS BILL | C |

```
1  File Header (Digital First Bank → Fed)
5  Batch A  ACME CORP  PPD PAYROLL   → 6+7(99) Maria, 6+7(99) James → 8
5  Batch B  SHOE STORE WEB PURCHASE  → 6+7(99) Priya → 8
5  Batch C  CITY GAS   PPD GAS BILL  → 6+7(99) utility → 8
9  File Control + padding
```

The copied header tells the ODFI at once which Originator and payment run a return belongs to; ACH platforms group returns automatically.

## Module 7 — Batch Control (8), File Control (9) and padding

Control records are plain-text checksums: a receiver recounts entries, re-adds dollars and recomputes the hash, and rejects the batch or file if anything disagrees.

### Batch Control (type 8)

| # | Positions | Len | Field | Type | Meaning |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | N | Always `8` |
| 2 | 2–4 | 3 | Service Class Code | N | Same as the Batch Header |
| 3 | 5–10 | 6 | Entry/Addenda Count | N | Type 6 + type 7 records in the batch |
| 4 | 11–20 | 10 | Entry Hash | N | Sum of every entry's 8-digit RDFI ID, rightmost 10 digits |
| 5 | 21–32 | 12 | Total Debit Entry Dollar Amount | N | Cents |
| 6 | 33–44 | 12 | Total Credit Entry Dollar Amount | N | Cents |
| 7 | 45–54 | 10 | Company Identification | A | Same as the Batch Header |
| 8 | 55–73 | 19 | Message Authentication Code | A | Optional; usually blank |
| 9 | 74–79 | 6 | Reserved | — | Blanks |
| 10 | 80–87 | 8 | Originating DFI Identification | N | Same as the Batch Header |
| 11 | 88–94 | 7 | Batch Number | N | Same as the Batch Header |

### File Control (type 9)

| # | Positions | Len | Field | Type | Meaning |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | Record Type Code | N | Always `9` |
| 2 | 2–7 | 6 | Batch Count | N | Batches in the file |
| 3 | 8–13 | 6 | Block Count | N | Total records ÷ 10, padding included |
| 4 | 14–21 | 8 | Entry/Addenda Count | N | All type 6 + 7 records |
| 5 | 22–31 | 10 | Entry Hash | N | Sum of batch hashes, rightmost 10 digits |
| 6 | 32–43 | 12 | Total Debit Entry Dollar Amount in File | N | Cents |
| 7 | 44–55 | 12 | Total Credit Entry Dollar Amount in File | N | Cents |
| 8 | 56–94 | 39 | Reserved | — | Blanks |

### Decoded sample (from the course's sample file)

Batch 1 (PPD payroll: two credits, one addenda):

```
822000000300164000030000000000000000004437751123456789                         123456780000001
```

`220` · count `000003` (2 entries + 1 addenda) · hash `0016400003` = 09100001 + 07300002 · debits `000000000000` · credits `000000443775` = $4,437.75 · `1123456789` · MAC and reserved blank · `12345678` · batch `0000001`.

File Control (3 batches, 14 real records):

```
9000003000002000000060026100010000001258999000000443775                                       
```

batches `000003` · blocks `000002` · entries+addenda `00000006` · hash `0026100010` · debits `000001258999` = $12,589.99 · credits `000000443775` = $4,437.75 · 39 blanks.

### Entry hash

| Entry | SEC | RDFI ID (4–11) |
| --- | --- | --- |
| 1 | PPD | 09100001 |
| 2 | PPD | 07300002 |
| 3 | CCD | 05300003 |
| 4 | WEB | 04400004 |
| Sum |  | 26100010 |

Addenda are not included. A sum longer than 10 digits keeps the rightmost 10; overflow is expected.

### Counting rules

- Entry/Addenda Count = type 6 + type 7 only; padding is never counted.
- Debit/credit totals are in cents, follow the Receiver-side convention, and count prenotes as zero.
- Block Count = total lines including padding ÷ 10.

### Balanced vs unbalanced files

Unbalanced: only the Originator's payments; the ODFI books the offset internally. Balanced: the offset is an entry in the file (e.g. a payroll file ending with a debit to the employer's own account), so debits equal credits. The ODFI decides which it accepts.

### Self-check

Score: 4/7. The misses were all about what gets counted where.

| # | Question | Answer | Why |
| --- | --- | --- | --- |
| 1 | 5 entries + 2 addenda: Entry/Addenda Count? | `000007` | Type 6 + 7 only |
| 2 | Hash of 09100001, 09100001, 02100002? | `0020300004` | Sum, zero-filled to 10 |
| 3 | Block Count for 23 records before padding? | `000003` (missed) | 23 → 30 lines; 30 ÷ 10 = 3 blocks, not 30 |
| 4 | 12-digit hash `123456789012`? | `3456789012` | Keep the rightmost 10 |
| 5 | Not repeated in the Batch Control? | Company Entry Description | Header only |
| 6 | Payroll file with an employer offset debit? | Balanced (missed) | Offset is inside the file |
| 7 | Padding in Entry/Addenda Count? | No (missed) | Padding counts only in Block Count |

```
Entry/Addenda Count = type 6 + type 7 only
Block Count         = ALL lines incl. padding ÷ 10
Balanced            = the offset entry is INSIDE the file
```

### Q&A

**Q: Is the padding before or after the File Control record?**

After. The File Control is always the last real record; padding follows it.

```
1  File Header
5  …batches…
8
9  File Control      ← last real record
9999…9999            ← padding
```

A parser treats the first type-9 record as the File Control and all-9 lines after it as padding. The File Control's Block Count includes the padding that follows it, so work out the padding first, then write the Block Count.

## Module 8 — SEC codes built differently

File Header, File Control and padding never change; some SEC codes rearrange the Entry Detail, require addenda, or replace the Batch Header. Rule of thumb: a code that changes who is identified (IAT, CTX), what source document it came from (check conversion) or where it happened (card codes) changes the layout.

| Code | What it is | How it differs structurally |
| --- | --- | --- |
| CTX — Corporate Trade Exchange | B2B payments with heavy remittance | Up to 9,999 05 addenda carrying a full ANSI ASC X12 set (e.g. 820). Entry: 55–58 Number of Addenda Records; 59–74 Receiving Company Name/ID (16) |
| IAT — International ACH Transaction | Any payment where a financial agency outside U.S. territorial jurisdiction is involved | Own Batch Header (FX indicators, destination country, currency codes) and own entry layout (addenda count, 35-character foreign account number, OFAC screening indicators). 7–12 addenda: types 10–16 mandatory (names, addresses, banks, reason for payment), 17 and 18 optional. Not Same Day eligible |
| POS, SHR, MTE — card-based | Debits at terminals: point of sale, shared networks, ATMs | 02 addenda with terminal ID, location, date/time. MTE uses the CIE name/ID swap |
| ARC, BOC, POP, RCK, XCK — check conversion | Paper checks converted to ACH debits | 40–54 = Check Serial Number; POP also fits terminal city and state there. Single-entry, no addenda |
| TEL — telephone-initiated | Consumer debits authorized by phone | WEB-style Payment Type Code in 77–78; no addenda (79 always `0`) |
| ENR, DNE — government notices | Enrollment for federal benefits; death notification | Zero-dollar; structured, delimited data in the 05 addenda. Automated enrollment uses `AUTOENROLL` |
| COR — NOCs | Notifications of Change | Own SEC code with the 98 addenda (Module 6) |
| ADV, ACK/ATX, TRC/TRX | Operator accounting advice; CCD/CTX acknowledgments; truncated checks | ADV has its own layout; ACK/ATX zero-dollar acknowledgments (ATX may carry addenda); TRX allows many addenda |

Nacha's developer guide confirms IAT uses different batch layouts and is excluded from Same Day ACH, and CTX supports up to 9,999 addenda; IAT's 7–12 addenda come from Nacha's IAT data-element guide. Other field positions follow Rules Appendix Three; confirm against the current Rules.

### Self-check

Score: 4/7, one pass.

| # | Question | Answer | Why |
| --- | --- | --- | --- |
| 1 | 60 invoices, vendor wants X12 820 | CTX | Many invoices + X12 |
| 2 | U.S. company pays a Mexican supplier via its U.S. bank | IAT | A foreign bank is involved |
| 3 | Minimum IAT addenda | 7 | Types 10–16 mandatory |
| 4 | Where CTX states the addenda count | 55–58 (missed) | 79 is only a yes/no flag; 84–87 is each addenda's sequence number |
| 5 | Check-conversion entries, positions 40–54 | Check Serial Number (passed) | The check number identifies the paper; POP adds terminal city/state |
| 6 | WEB-style layout, never addenda | TEL (missed) | POS uses 02 addenda, so it can't be the no-addenda code |
| 7 | Card-entry addenda type | 02 | Terminal and card details |

## Sources and caveats

Official Nacha sources are used throughout; a few FedACH-specific points cite the Federal Reserve (frbservices.org) where Nacha publishes nothing. Where a detail comes from the Nacha Operating Rules, Appendix Three (sold by Nacha, not published openly), it is flagged in its module.

- [Nacha ACH Guide for Developers — ACH File Overview](https://achdevguide.nacha.org/ach-file-overview)
- [Nacha ACH Guide for Developers — ACH File Details](https://achdevguide.nacha.org/ach-file-details)
- [Nacha — Company Entry Descriptions (PAYROLL, PURCHASE)](https://www.nacha.org/rules/risk-management-topics-company-entry-descriptions)
- [Nacha — Micro-Entries](https://www.nacha.org/micro-entries)
- [Nacha ISO 20022 mapping guide (camt.053 returns)](https://www.nacha.org/system/files/2023-08/NACHA_ISO20022_Guide_camt.053_returns%2008-09-23.pdf)
- [Nacha — IAT Specific Data Elements](https://www.nacha.org/system/files/2023-04/IAT-Specific-Data-Elements.pdf)
