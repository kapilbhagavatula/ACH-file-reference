# 03 — SEC code matrix

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

Authority codes: PUB = official public Nacha guidance · RULES = licensed Nacha Operating Rules, needs authorized verification · FED = Federal Reserve public material · REC = engineering recommendation · ILL = illustrative · UNV = unverified.

Codes listed are those covered by this knowledge base. Names, statuses and details beyond PPD/CCD/WEB/CIE need verification against the current Nacha Rules; no code is marked retired here because retirement status was not verified.

Common records (File Header, Batch Header, Batch Control, File Control, padding) are shared by every SEC code except where noted (IAT has its own Batch Header). SEC codes differ in the Entry Detail layout, addenda rules and business rules.

| Code | Name | Receiver | Direction | Entry layout | Addenda | Coverage | Authority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| PPD | Prearranged Payment and Deposit | Consumer | Credit or debit | ED_PPD_CCD | 0 or 1 type 05 | Detailed | PUB |
| CCD | Corporate Credit or Debit | Non-consumer | Credit or debit | ED_PPD_CCD | 0 or 1 type 05 ("CCD+") | Detailed | PUB |
| WEB | Internet-Initiated/Mobile Entry | Consumer | Debit; credit only for P2P | ED_WEB_TEL | 0 or 1 type 05 | Detailed | PUB |
| CIE | Customer Initiated Entry | Non-consumer (biller) | Credit only | ED_CIE_MTE | 0 or 1 type 05 | Detailed | PUB |
| TEL | Telephone-Initiated Entry | Consumer | Debit | ED_WEB_TEL | None (indicator 0) | Overview | RULES |
| CTX | Corporate Trade Exchange | Non-consumer | Credit or debit | Own layout (not modeled) | Up to 9,999 type 05 | Overview | PUB |
| IAT | International ACH Transaction | Any | Credit or debit | Own batch header and entry (not modeled) | 7–12 (types 10–16 mandatory; 17, 18 optional) | Overview | PUB |
| POS | Point-of-Sale Entry | Consumer | Debit (mostly) | Own layout (not modeled) | Type 02 | Overview | RULES |
| SHR | Shared Network Transaction | Consumer | Debit (mostly) | Own layout (not modeled) | Type 02 | Overview | RULES |
| MTE | Machine Transfer Entry | Consumer | Credit or debit | ED_CIE_MTE (name/ID swap) | Type 02 | Overview | RULES |
| ARC | Accounts Receivable Entry | Consumer | Debit | Check Serial Number in 40–54 (not modeled) | None | Overview | RULES |
| BOC | Back Office Conversion | Consumer or business | Debit | Check Serial Number in 40–54 (not modeled) | None | Overview | RULES |
| POP | Point-of-Purchase Entry | Consumer | Debit | 40–54 holds check serial + terminal city/state (not modeled) | None | Overview | RULES |
| RCK | Re-presented Check Entry | Consumer | Debit | Check Serial Number (not modeled) | None | Overview | RULES |
| XCK | Destroyed Check Entry | Any | Debit | Not modeled | None | Overview | RULES |
| ENR | Automated Enrollment Entry | Federal agency | Zero-dollar | PPD-style + structured 05 addenda | Type 05, structured | Overview | RULES |
| DNE | Death Notification Entry | Bank / account holder | Zero-dollar | Structured 05 addenda | Type 05, structured | Overview | RULES |
| COR | Notification of Change / Refused NOC | ODFI | Zero-dollar | Return-style entry + type 98 | Type 98 | Detailed (addenda) | RULES |
| ADV | Automated Accounting Advice | Bank | Advice | Own layout (not modeled) | None | Overview | RULES |
| ACK | Acknowledgment Entry (CCD) | Originator | Zero-dollar | Not modeled | 0 or 1 | Overview | RULES |
| ATX | Financial EDI Acknowledgment (CTX) | Originator | Zero-dollar | Not modeled | Addenda allowed | Overview | RULES |
| TRC | Truncated Entry | Bank | Debit | Not modeled | None | Overview | RULES |
| TRX | Check Truncation Entries Exchange | Bank | Debit | Not modeled | Many | Overview | RULES |

## Purpose and notes

- **PPD** — Consumer credits (payroll, pensions, refunds) and pre-authorized consumer debits. Wage credits use PAYROLL. Debit authorization: written and signed or similarly authenticated (RULES).
- **CCD** — Business-to-business payments, collections, cash concentration. Fields 7/8 named Identification Number / Receiving Company Name. HCCLAIMPMT for Health Care EFT. Corporate unauthorized return R29 (RULES).
- **WEB** — Consumer debits authorized online or on mobile; person-to-person credits. 77–78 Payment Type Code. Fraud screening incl. account validation on first use. PURCHASE for online purchases of physical goods.
- **CIE** — Consumer-initiated credit to a biller through a bill-payment service provider. Name 40–54 (15) and ID 55–76 (22) swapped versus PPD.
- **TEL** — Consumer debits authorized by phone. Payment Type Code in 77–78.
- **CTX** — B2B payments with extensive remittance (ANSI ASC X12, e.g. 820). 55–58 Number of Addenda Records; 59–74 Receiving Company Name/ID (RULES).
- **IAT** — Payments involving a financial agency outside U.S. territorial jurisdiction. Not eligible for Same Day ACH. Layout details RULES.
- **POS** — Debit at an electronic terminal.
- **SHR** — Card transaction through a shared network.
- **MTE** — ATM transfers.
- **ARC** — Consumer check received by mail/drop box converted to ACH debit.
- **BOC** — Check converted in the back office after point-of-purchase receipt.
- **POP** — Check converted at the point of purchase.
- **RCK** — Returned paper check re-presented as ACH debit.
- **XCK** — Item for a destroyed or lost check. Uncommon.
- **ENR** — Enrollment for federal government benefit payments. AUTOENROLL description for automated enrollment.
- **DNE** — Federal agency notice of a beneficiary's death.
- **COR** — RDFI tells ODFI to correct data; ODFI may refuse.
- **ADV** — ACH Operator accounting advice to banks. Originator Status Code 0.
- **ACK** — Zero-dollar acknowledgment of a CCD credit.
- **ATX** — Zero-dollar acknowledgment of a CTX credit.
- **TRC** — Truncated check entries. Uncommon.
- **TRX** — Truncated check entries with addenda. Uncommon.

## Entry Detail differences among the detailed codes

| Positions | PPD | CCD | WEB / TEL | CIE / MTE |
| --- | --- | --- | --- | --- |
| 1–39 | Same | Same | Same | Same |
| 40–54 (15) | Individual Identification Number | Identification Number | Individual Identification Number (P2P credit: sending consumer's name) | **Individual Name** |
| 55–76 (22) | Individual Name | Receiving Company Name | Individual Name | **Individual Identification Number** (consumer's account at the biller) |
| 77–78 (2) | Discretionary Data | Discretionary Data | **Payment Type Code** (R / S) | Discretionary Data |
| 79–94 | Same | Same | Same (TEL: 79 always 0) | Same |

## Choosing between PPD, CCD, WEB, CIE

1. Receiver is a business → CCD (CTX for heavy remittance).
2. A consumer pushes a credit to a biller through bill pay → CIE.
3. A consumer authorized a debit online or in an app → WEB debit; consumer-to-consumer push → WEB credit.
4. Prearranged with a consumer by other means (paper form, employer setup) → PPD.

