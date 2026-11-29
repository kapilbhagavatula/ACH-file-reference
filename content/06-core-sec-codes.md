# PPD, CCD, WEB and CIE

The SEC code in the Batch Header (51–53) is the batch's rulebook. It tells every bank whether the Receiver is a consumer or a business, how the payment was authorized, and which Entry Detail layout to read. These four codes share one 94-character skeleton and are covered here in full; everything below comes from Nacha's public developer guidance. {PUB}

| | PPD | CCD | WEB | CIE |
| --- | --- | --- | --- | --- |
| Name | Prearranged Payment and Deposit | Corporate Credit or Debit | Internet-Initiated / Mobile Entry | Customer Initiated Entry |
| Receiver | Consumer | Business | Consumer | Biller (a business) |
| Direction | Credit or debit | Credit or debit | Debits; credits only person-to-person | Credit only |
| Authorization (Developer Guide) | Obtained in writing; direct deposit may be oral or non-written | Agreement required for transfers between companies | Debits authorized over the internet or a wireless network, which may be "similarly authenticated"; P2P credits need no Receiver authorization | Presumed agreement between consumer and company or paying agent |
| Typical use | Payroll, recurring bill debits | Vendor payments, cash concentration, disbursement accounts | E-commerce, P2P apps | Paying a utility from your bank's bill pay |
| Addenda | 0 or 1 (PPD+) | 0 or 1 (CCD+) | 0 or 1 | 0 or 1 |
| Layout difference | Baseline | Fields 7–8 renamed | 77–78 = Payment Type Code | Name and ID swap places and sizes |

## PPD — Prearranged Payment and Deposit

The consumer workhorse: single or recurring consumer credits and debits. Credits cover payroll, pensions and refunds; debits are collections the consumer authorized in advance, such as an insurance premium or mortgage payment. Positions 40–54 hold the Individual Identification Number (an employee or customer number — not an SSN, since Receivers can see it) and 55–76 the Individual Name. Wage credits must use `PAYROLL`.

## CCD — Corporate Credit or Debit

Business to business: single or recurring corporate credits and debits for vendor payments, cash concentration, and payroll or other disbursement accounts. Same positions as PPD, different names: **Identification Number** (40–54) and **Receiving Company Name** (55–76). With one 05 addenda it's called **CCD+**, carrying remittance such as an invoice reference — or, for tax payments, the TXP convention, which is set by each taxing agency rather than by an official SEC code. Health-care claim payments use the description `HCCLAIMPMT`.

## WEB — Internet-Initiated / Mobile Entry

Consumer payments authorized online or in an app.

{{sample:entry_web}}

{{fields:ED_WEB}}

- **Payment Type Code (77–78)** replaces Discretionary Data: `R` recurring, `S` single.
- **Debits** are authorized over the internet or a wireless network (oral authorization by phone is a different code). An electronic authorization can meet the "in writing" requirement when it is displayed for the consumer to read, clearly identified as an authorization, and written in plain terms.
- **Credits** are person-to-person transfers only, and positions 40–54 must then identify the consumer who sent the money.
- Online purchases of physical goods must use `PURCHASE`.

## CIE — Customer Initiated Entry

The reverse of most consumer payments: **the consumer starts it**, by telling a bill-payment service provider (often their own bank's bill pay) to pay a biller. It's always a credit, sent to a business.

{{sample:cie}}

{{fields:ED_CIE}}

The name and ID **swap places and sizes**: the consumer's name moves to 40–54 and shrinks to 15 characters; the Individual Identification Number moves to 55–76 and grows to 22 — room for the consumer's **account number with the biller**, which is how the utility knows whose bill was paid. A bill-pay system that builds CIE entries with the PPD layout puts the name where the biller expects the account number, and the payment can't be applied.

## WEB or CIE? Pull versus push

Both start with a consumer online, but they run in opposite directions.

| | WEB debit | WEB credit (P2P) | CIE |
| --- | --- | --- | --- |
| Consumer's action | Lets a merchant or biller **pull** money | Tells an app to **push** money to a person | Tells their bank's bill pay to **push** money to a biller |
| Originator | Merchant or biller | P2P provider, for the consumer | Consumer, through the bill-pay provider |
| Receiver | The consumer | Another consumer | The biller |
| Sending bank | Merchant's bank | P2P provider's bank | Consumer's bank or bill-pay provider |

Paying the electric bill **on the utility's website** (you enter your bank details; the utility debits you) is a WEB debit. Paying the same bill **from your bank's bill pay** (your bank pushes a credit to the utility) is a CIE. The risk sits in different places: with a WEB debit the merchant pulled the money, so it carries the risk of the consumer disputing the debit; with a CIE the consumer pushed it, so disputes run through the bill-pay provider. {REC}

> **Is CIE only for bill payments?** The Developer Guide describes CIE as a consumer-initiated credit through a bill payment service provider to pay bills. A person paying another **person** is a WEB credit; a business paying a business is CCD. {PUB}

> **A consumer pays a business outside bill pay** — for example, adding a contractor as a payee and sending an ACH. This sits outside the Developer Guide's description of CIE, and the account details alone don't reveal whether the payee's account is a business or a personal one. Banks usually settle the classification in product design (asking "business or person?" when the payee is added) and confirm it with their Nacha experts. {UNV}

## Choosing the code

1. The Receiver is a business → **CCD**.
2. A consumer pushes a credit to a biller through bill pay → **CIE**.
3. A consumer authorized a debit online or in an app → **WEB** debit; consumer-to-consumer push → **WEB** credit.
4. Pre-arranged with a consumer some other way (a paper form, an employer setup) → **PPD**.
