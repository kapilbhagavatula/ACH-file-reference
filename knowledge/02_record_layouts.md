# 02 — Record layouts and field definitions

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

Authority codes: PUB = official public Nacha guidance · RULES = licensed Nacha Operating Rules, needs authorized verification · FED = Federal Reserve public material · REC = engineering recommendation · ILL = illustrative · UNV = unverified.

Generated from `data/record_layouts.json` (stable field IDs like `BH-07`). Positions are 1-based and inclusive; every record is 94 characters.

## FH — File Header

Record type code `1` · applies to: ALL · authority: PUB · sources: S01, S02

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FH-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 1. | 1 |  |
| FH-02 | 2–3 | 2 | Priority Code | Numeric | Required | Always 01. | 01 |  |
| FH-03 | 4–13 | 10 | Immediate Destination | Alphanumeric | Required | Blank + 9-digit routing number of the file's receiver (your ODFI, or the Fed/ACH Operator). | Space + 9-digit routing number (b TTTTAAAAC) | ` 123456780` |
| FH-04 | 14–23 | 10 | Immediate Origin | Alphanumeric | Required | Blank + sender's routing number; many ODFIs ask companies for their 10-character Company ID. | Space + 9-digit routing number, or a 10-character ID agreed with the ODFI | ` 123456780` |
| FH-05 | 24–29 | 6 | File Creation Date | Numeric | Required | YYMMDD. | YYMMDD | `261125` |
| FH-06 | 30–33 | 4 | File Creation Time | Numeric | Optional | HHMM, optional. | HHMM (24-hour) | `2015` |
| FH-07 | 34 | 1 | File ID Modifier | Alphanumeric | Required | A–Z, 0–9: separates same-day files from the same origin to the same destination. | A–Z; 0–9 | `A` |
| FH-08 | 35–37 | 3 | Record Size | Numeric | Required | Always 094. | 094 |  |
| FH-09 | 38–39 | 2 | Blocking Factor | Numeric | Required | Always 10. | 10 |  |
| FH-10 | 40 | 1 | Format Code | Numeric | Required | Always 1. | 1 |  |
| FH-11 | 41–63 | 23 | Immediate Destination Name | Alphanumeric | Optional | Receiver's name, optional. |  |  |
| FH-12 | 64–86 | 23 | Immediate Origin Name | Alphanumeric | Optional | Sender's name, optional. |  |  |
| FH-13 | 87–94 | 8 | Reference Code | Alphanumeric | Optional | Sender's own use, optional. |  |  |

**Dependencies:**

- FH-03: Routing number of the file receiver; FedACH value comes from each bank's FedACH setup
- FH-07: Must differ for each file with the same origin, destination and creation date

## BH — Company/Batch Header

Record type code `5` · applies to: ALL except IAT · authority: PUB · sources: S02

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BH-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 5. | 5 |  |
| BH-02 | 2–4 | 3 | Service Class Code | Numeric | Required | 200 mixed, 220 credits only, 225 debits only. | 200 mixed; 220 credits only; 225 debits only |  |
| BH-03 | 5–20 | 16 | Company Name | Alphanumeric | Required | Originator's name as the Receiver knows it; shows on statements. |  | `ACME CORP` |
| BH-04 | 21–40 | 20 | Company Discretionary Data | Alphanumeric | Optional | Originator/ODFI codes for special handling of the batch. |  |  |
| BH-05 | 41–50 | 10 | Company Identification | Alphanumeric | Required | Originator ID assigned by the ODFI, often 1 + tax ID. |  | `1123456789` |
| BH-06 | 51–53 | 3 | Standard Entry Class Code | Alphanumeric | Required | PPD, CCD, WEB, CIE… one per batch. | PPD; CCD; WEB; CIE; TEL; CTX; IAT (own header); … |  |
| BH-07 | 54–63 | 10 | Company Entry Description | Alphanumeric | Required | Purpose shown to the Receiver; PAYROLL, PURCHASE, REVERSAL… where required. |  | `PAYROLL` |
| BH-08 | 64–69 | 6 | Company Descriptive Date | Alphanumeric | Optional | Statement date in any format; not used in processing. |  | `NOV 25` |
| BH-09 | 70–75 | 6 | Effective Entry Date | Numeric | Required | YYMMDD intended settlement banking day. | YYMMDD; a valid banking day | `261125` |
| BH-10 | 76–78 | 3 | Settlement Date (Julian) | Numeric | Inserted by ACH Operator (leave blank) | Blank; inserted by the ACH Operator. |  |  |
| BH-11 | 79 | 1 | Originator Status Code | Alphanumeric | Required | 1 = ODFI is a depository institution bound by the Nacha Rules. | 1 (typical); 0 and 2: see OPEN Q1 |  |
| BH-12 | 80–87 | 8 | Originating DFI Identification | Numeric | Required | First 8 digits of the ODFI routing number; first 8 of every trace number. |  | `12345678` |
| BH-13 | 88–94 | 7 | Batch Number | Numeric | Required | Ascending within the file; repeated in the Batch Control. |  | `0000001` |

**Dependencies:**

- BH-02: BC-02 must match
- BH-02: Must agree with the transaction codes in the batch (VR-020)
- BH-05: BC-07 must match
- BH-05: Batching key (BAT-001)
- BH-06: Selects the Entry Detail layout
- BH-06: Batching key (BAT-001)
- BH-07: Required words for some payments (data/company_entry_descriptions.json)
- BH-07: Batching key (BAT-001)
- BH-09: Batching key (BAT-001)
- BH-09: Same-day date → Same Day ACH (BAT-012)
- BH-12: First 8 digits of every trace number in the batch
- BH-12: BC-10 must match
- BH-13: Ascending within the file
- BH-13: BC-11 must match
- BH-11: Value 1 is PUB; values 0 and 2 are RULES (OPEN Q1)

## ED_PPD_CCD — Entry Detail — PPD / CCD layout

Record type code `6` · applies to: PPD, CCD · authority: PUB · sources: S02

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ED_PPD_CCD-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |  |
| ED_PPD_CCD-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… | See data/transaction_codes.json | `22` |
| ED_PPD_CCD-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. |  | `09100001` |
| ED_PPD_CCD-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. |  | `9` |
| ED_PPD_CCD-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. | Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_PPD_CCD-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. | Cents, no decimal point, zero-filled | `0000245050` |
| ED_PPD_CCD-07 | 40–54 | 15 | Individual ID Number / Identification Number | Alphanumeric | Optional | Originator's reference for the Receiver. |  |  |
| ED_PPD_CCD-08 | 55–76 | 22 | Individual Name / Receiving Company Name | Alphanumeric | Required | Receiver's name. |  |  |
| ED_PPD_CCD-09 | 77–78 | 2 | Discretionary Data | Alphanumeric | Optional | ODFI/Originator codes. |  |  |
| ED_PPD_CCD-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 none, 1 an addenda follows. | 0; 1 |  |
| ED_PPD_CCD-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. | ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

**Dependencies:**

- ED_PPD_CCD-02: Service Class Code of the batch
- ED_PPD_CCD-02: Debit/credit totals in BC
- ED_PPD_CCD-03: Summed into Entry Hash (BC-04, FC-05)
- ED_PPD_CCD-04: Check-digit rule VR-004
- ED_PPD_CCD-06: Debit or credit total in BC by transaction code
- ED_PPD_CCD-10: 1 ⇒ next record is an addenda (VR-007)
- ED_PPD_CCD-11: Starts with BH-12 (VR-006)
- ED_PPD_CCD-11: Unique, ascending within the batch (BAT-010)

## ED_WEB_TEL — Entry Detail — WEB / TEL layout

Record type code `6` · applies to: WEB, TEL · authority: PUB · sources: S02

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ED_WEB_TEL-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |  |
| ED_WEB_TEL-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… | See data/transaction_codes.json | `22` |
| ED_WEB_TEL-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. |  | `09100001` |
| ED_WEB_TEL-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. |  | `9` |
| ED_WEB_TEL-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. | Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_WEB_TEL-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. | Cents, no decimal point, zero-filled | `0000245050` |
| ED_WEB_TEL-07 | 40–54 | 15 | Individual Identification Number | Alphanumeric | Conditional | Optional on debits; on P2P credits, the sending consumer's name. |  |  |
| ED_WEB_TEL-08 | 55–76 | 22 | Individual Name | Alphanumeric | Required | Receiver's name. |  |  |
| ED_WEB_TEL-09 | 77–78 | 2 | Payment Type Code | Alphanumeric | Required | R recurring, S single. (TEL blank allowed: unverified, OPEN Q4) |  |  |
| ED_WEB_TEL-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | WEB 0 or 1; TEL always 0. | 0; 1 |  |
| ED_WEB_TEL-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. | ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

**Dependencies:**

- ED_WEB_TEL-02: Service Class Code of the batch
- ED_WEB_TEL-02: Debit/credit totals in BC
- ED_WEB_TEL-03: Summed into Entry Hash (BC-04, FC-05)
- ED_WEB_TEL-04: Check-digit rule VR-004
- ED_WEB_TEL-06: Debit or credit total in BC by transaction code
- ED_WEB_TEL-10: 1 ⇒ next record is an addenda (VR-007)
- ED_WEB_TEL-11: Starts with BH-12 (VR-006)
- ED_WEB_TEL-11: Unique, ascending within the batch (BAT-010)

## ED_CIE_MTE — Entry Detail — CIE / MTE layout

Record type code `6` · applies to: CIE, MTE · authority: PUB · sources: S02, S06

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ED_CIE_MTE-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 6. |  |  |
| ED_CIE_MTE-02 | 2–3 | 2 | Transaction Code | Numeric | Required | Account type + direction: 22 checking credit, 27 checking debit, 32/37 savings… | See data/transaction_codes.json | `22` |
| ED_CIE_MTE-03 | 4–11 | 8 | Receiving DFI Identification | Numeric | Required | First 8 digits of the RDFI routing number; summed into the entry hash. |  | `09100001` |
| ED_CIE_MTE-04 | 12 | 1 | Check Digit | Numeric | Required | 9th digit of the RDFI routing number. |  | `9` |
| ED_CIE_MTE-05 | 13–29 | 17 | DFI Account Number | Alphanumeric | Required | Receiver's account number, left-justified, space-filled. | Left-justified, space-filled; never zero-pad | `4433221100` |
| ED_CIE_MTE-06 | 30–39 | 10 | Amount | Numeric | Required | Cents, no decimal point. | Cents, no decimal point, zero-filled | `0000245050` |
| ED_CIE_MTE-07 | 40–54 | 15 | Individual Name | Alphanumeric | Required | The consumer paying (only 15 characters). |  |  |
| ED_CIE_MTE-08 | 55–76 | 22 | Individual Identification Number | Alphanumeric | Required | Consumer's ID with the biller, e.g. account number on the bill. |  |  |
| ED_CIE_MTE-09 | 77–78 | 2 | Discretionary Data | Alphanumeric | Optional | ODFI/Originator codes. |  |  |
| ED_CIE_MTE-10 | 79 | 1 | Addenda Record Indicator | Numeric | Required | 0 or 1. | 0; 1 |  |
| ED_CIE_MTE-11 | 80–94 | 15 | Trace Number | Numeric | Required | ODFI 8-digit ID + 7-digit sequence; unique, ascending. | ODFI 8-digit ID + 7-digit sequence | `123456780000001` |

**Dependencies:**

- ED_CIE_MTE-02: Service Class Code of the batch
- ED_CIE_MTE-02: Debit/credit totals in BC
- ED_CIE_MTE-03: Summed into Entry Hash (BC-04, FC-05)
- ED_CIE_MTE-04: Check-digit rule VR-004
- ED_CIE_MTE-06: Debit or credit total in BC by transaction code
- ED_CIE_MTE-10: 1 ⇒ next record is an addenda (VR-007)
- ED_CIE_MTE-11: Starts with BH-12 (VR-006)
- ED_CIE_MTE-11: Unique, ascending within the batch (BAT-010)

## AD05 — Addenda — type 05 (payment related information)

Record type code `7` · applies to: PPD, CCD, WEB, CIE, CTX · authority: PUB · sources: S02

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AD05-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 7. |  |  |
| AD05-02 | 2–3 | 2 | Addenda Type Code | Numeric | Required | 05 payment information. | 05 |  |
| AD05-03 | 4–83 | 80 | Payment Related Information | Alphanumeric | Optional | Free text or a standard format (X12, TXP, 835 TRN). |  |  |
| AD05-04 | 84–87 | 4 | Addenda Sequence Number | Numeric | Required | 0001 for the single addenda on PPD/CCD/WEB/CIE. | 0001 for PPD/CCD/WEB/CIE |  |
| AD05-05 | 88–94 | 7 | Entry Detail Sequence Number | Numeric | Required | Last 7 digits of the related entry's trace number. |  |  |

**Dependencies:**

- AD05-05: = last 7 digits of the related entry trace number

## AD99 — Addenda — type 99 (return)

Record type code `7` · applies to: Returns (original SEC code) · authority: RULES · sources: S08

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AD99-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 7. |  |  |
| AD99-02 | 2–3 | 2 | Addenda Type Code | Numeric | Required | 99 return. |  |  |
| AD99-03 | 4–6 | 3 | Return Reason Code | Alphanumeric | Required | R01, R02, R03… |  |  |
| AD99-04 | 7–21 | 15 | Original Entry Trace Number | Numeric | Required | Trace of the entry being returned. |  |  |
| AD99-05 | 22–27 | 6 | Date of Death | Numeric | Conditional | YYMMDD, only R14/R15. |  |  |
| AD99-06 | 28–35 | 8 | Original Receiving DFI Identification | Numeric | Required | RDFI of the original entry. |  |  |
| AD99-07 | 36–79 | 44 | Addenda Information | Alphanumeric | Optional | RDFI free text. |  |  |
| AD99-08 | 80–94 | 15 | Trace Number | Numeric | Required | Same as the return entry's trace. |  |  |

## AD98 — Addenda — type 98 (notification of change)

Record type code `7` · applies to: COR · authority: RULES · sources: S08

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| AD98-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 7. |  |  |
| AD98-02 | 2–3 | 2 | Addenda Type Code | Numeric | Required | 98 Notification of Change. |  |  |
| AD98-03 | 4–6 | 3 | Change Code | Alphanumeric | Required | C01 account, C02 routing, C03 both, C05 transaction code… |  |  |
| AD98-04 | 7–21 | 15 | Original Entry Trace Number | Numeric | Required | Trace of the original entry. |  |  |
| AD98-05 | 22–27 | 6 | Reserved | Blank | Reserved (blank) | Blanks. |  |  |
| AD98-06 | 28–35 | 8 | Original Receiving DFI Identification | Numeric | Required | RDFI of the original entry. |  |  |
| AD98-07 | 36–64 | 29 | Corrected Data | Alphanumeric | Required | The corrected value. |  |  |
| AD98-08 | 65–79 | 15 | Reserved | Blank | Reserved (blank) | Blanks. |  |  |
| AD98-09 | 80–94 | 15 | Trace Number | Numeric | Required | RDFI's trace for the NOC. |  |  |

## BC — Company/Batch Control

Record type code `8` · applies to: ALL · authority: PUB · sources: S02

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BC-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 8. |  |  |
| BC-02 | 2–4 | 3 | Service Class Code | Numeric | Required | Same as the Batch Header. |  |  |
| BC-03 | 5–10 | 6 | Entry/Addenda Count | Numeric | Required | Type 6 + type 7 records in the batch. |  |  |
| BC-04 | 11–20 | 10 | Entry Hash | Numeric | Required | Sum of 8-digit RDFI IDs, rightmost 10 digits. |  |  |
| BC-05 | 21–32 | 12 | Total Debit Entry Dollar Amount | Numeric | Required | Cents. |  |  |
| BC-06 | 33–44 | 12 | Total Credit Entry Dollar Amount | Numeric | Required | Cents. |  |  |
| BC-07 | 45–54 | 10 | Company Identification | Alphanumeric | Required | Same as the Batch Header. |  |  |
| BC-08 | 55–73 | 19 | Message Authentication Code | Alphanumeric | Optional | Optional, usually blank. |  |  |
| BC-09 | 74–79 | 6 | Reserved | Blank | Reserved (blank) | Blanks. |  |  |
| BC-10 | 80–87 | 8 | Originating DFI Identification | Numeric | Required | Same as the Batch Header. |  |  |
| BC-11 | 88–94 | 7 | Batch Number | Numeric | Required | Same as the Batch Header. |  |  |

**Dependencies:**

- BC-03: Count of type 6 + type 7 records in the batch
- BC-04: Σ entry RDFI IDs (positions 4–11), rightmost 10 digits

## FC — File Control

Record type code `9` · applies to: ALL · authority: PUB · sources: S02

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FC-01 | 1 | 1 | Record Type Code | Numeric | Required | Always 9. |  |  |
| FC-02 | 2–7 | 6 | Batch Count | Numeric | Required | Number of batches. |  |  |
| FC-03 | 8–13 | 6 | Block Count | Numeric | Required | All lines incl. padding ÷ 10. |  |  |
| FC-04 | 14–21 | 8 | Entry/Addenda Count | Numeric | Required | All type 6 + 7 records. |  |  |
| FC-05 | 22–31 | 10 | Entry Hash | Numeric | Required | Sum of batch hashes, rightmost 10 digits. |  |  |
| FC-06 | 32–43 | 12 | Total Debit Entry Dollar Amount in File | Numeric | Required | Cents. |  |  |
| FC-07 | 44–55 | 12 | Total Credit Entry Dollar Amount in File | Numeric | Required | Cents. |  |  |
| FC-08 | 56–94 | 39 | Reserved | Blank | Reserved (blank) | Blanks. |  |  |

## PAD — Padding (filler) record

Record type code `9` · applies to: ALL · authority: PUB · sources: S01

| ID | Pos | Len | Field | Type | Requirement | Meaning | Values / format | Example |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PAD-01 | 1–94 | 94 | Filler | Numeric | Required | All 9s after the File Control, to reach a multiple of 10 records. |  | `9999999999… (94 nines)` |

