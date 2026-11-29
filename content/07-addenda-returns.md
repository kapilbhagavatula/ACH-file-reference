# Addenda, returns and change notices

The type 7 record carries additional information about a payment. This chapter covers the 05 addenda an Originator sends with PPD, CCD, WEB and CIE entries, and the two addenda banks use to send exceptions back: type 99 for returns and type 98 for Notifications of Change. The 98 and 99 layouts come from Nacha's public ISO 20022 guide to mapping returns and NOCs (August 2023). {PUB}

## The 05 addenda

An addenda belongs to the **one entry directly above it** — never to the batch. Three things tie it to that entry: it sits immediately beneath it, the entry's position 79 is `1`, and the addenda's positions 88–94 repeat the last 7 digits of the entry's trace number. Information about the whole batch goes in the Batch Header instead; there is no batch-level addenda. {PUB}

{{sample:entry_with_addenda}}

{{fields:AD05}}

PPD, CCD, WEB and CIE allow at most one addenda per entry, so the sequence number is `0001`. For these codes the addenda type code (positions 2–3) is always `05`. {PUB}

**What goes in the 80 characters.** Free text, or a standard format agreed between the parties:

- **B2B remittance (CCD+):** an invoice reference so the vendor can apply the cash, often written as an X12 segment such as `RMR*IV*2026-1188**12500.00\`.
- **Tax payments:** many taxing agencies accept ACH payments carrying a TXP addenda — a convention set by each agency, not an official SEC code. {PUB}
- **Consumer payments (PPD or WEB):** a policy, loan or utility account number, a pay period, or an order number.

> **Description vs addenda.** The Company Entry Description labels the whole batch in 10 characters ("these are invoice payments"); the addenda carries the details of one payment in 80 ("this one pays invoice 2026-1188"). Ten characters can't hold an invoice number for each of 500 payments — that is why both exist.

## Returns

When a receiving bank (RDFI) can't or won't post an entry, it **returns** it to the originating bank (ODFI) with a **return reason code** explaining why. The return is matched to the original payment by its original trace number — which is why every trace number must be unique. {REC}

The reason code is the part most teams work with day to day. Choosing between the account-related codes, using Nacha's own titles: {PUB}

| Situation | Code | Nacha title |
| --- | --- | --- |
| The number looks valid but the bank has no such account | R03 | No Account / Unable to Locate Account |
| The number can't be valid (wrong length or format) | R04 | Invalid Account Number Structure |
| The account existed but is closed | R02 | Account Closed |
| Not enough money | R01 | Insufficient funds |
| The consumer says they never authorized the debit | R10 | Customer Advises Originator is Not Known to Receiver and/or Originator is Not Authorized by Receiver to Debit Receiver's Account |

Nacha monitors how often each Originator's entries come back; for example, its administrative return rate level of 3.0% covers R02, R03 and R04. {PUB}

All 70 return reason codes, with Nacha's official titles and grouped by category, are on the [Return and NOC codes](#returns) page.

### How a return entry is built

A return is a new entry, sent by the RDFI, that copies the original and changes only what's needed to send it back. Per Nacha's public mapping guide, every field stays as it was in the original **unless** listed here: {PUB}

| Record | What changes |
| --- | --- |
| Batch Header | Originating DFI Identification (80–87) becomes the returning bank's routing number; Originator Status Code (79) reflects the returning bank; it assigns its own Batch Number (88–94) |
| Entry Detail | Transaction Code (2–3) changes to the matching return code (see below); Receiving DFI Identification and Check Digit (4–12) become the **original ODFI**, so the return is routed back; the returning bank assigns a new Trace Number (80–94) |
| Addenda | A type 99 addenda is added, carrying the return reason code, the **original** trace number and the original RDFI |

Everything else — SEC code, Company Name and ID, Company Entry Description, account number, amount, name and ID — is copied from the original, so the Originator recognizes its own payment. Because the batch header is copied, a returned PPD entry comes back in a PPD batch. {PUB}

**Which transaction code a return uses.** Change the second digit of the original code to 1 for a credit or 6 for a debit; the account digit stays the same: {GOV}

| Original entry | Original codes | Return or NOC code |
| --- | --- | --- |
| Checking credit | 22, 23, 24 | 21 |
| Checking debit | 27, 28, 29 | 26 |
| Savings credit | 32, 33, 34 | 31 |
| Savings debit | 37, 38, 39 | 36 |
| General-ledger credit / debit | 42–44 / 47–49 | 41 / 46 |
| Loan credit / debit | 52–54 / 55 | 51 / 56 |

The same codes are used for NOCs. Here is a complete return of the first payroll credit from the sample file — code 22 becomes 21, and positions 4–12 now point back to the original ODFI:

{{sample:return_addenda}}

{{fields:AD99}}

**Matching a return.** The ODFI matches on the Original Entry Trace Number (positions 7–21), not on the return's own trace number. That is why every trace number an ODFI sends must be unique. {REC}

**Dishonored and contested returns.** An ODFI can dishonor a return that was sent wrongly (codes R61–R70), and the RDFI can contest that (R71–R77). Their titles are on the Return and NOC codes page; their record layouts aren't in Nacha's free material, so they aren't covered here.

## Notifications of Change

A **Notification of Change (NOC)** means the payment **posted**, but some of the information was wrong: the RDFI tells the ODFI what to correct before the next payment. Each NOC carries a **change code** — C01 for an incorrect account number, C02 for an incorrect routing number, C05 for an incorrect transaction code, and so on. The full list with Nacha's titles is on the [Return and NOC codes](#returns) page. Originators should update their records before sending more entries to that account. {PUB}

An automated NOC travels as a **COR** entry (the SEC code for Notifications of Change and refused NOCs). Its entry detail has the same layout as a PPD or CCD entry, uses the return/NOC transaction code (21, 26, 31, 36…), and moves no money: a non-zero amount on a NOC is an error under return code R19. The correction itself is in a type 98 addenda: {PUB}

{{sample:noc_addenda}}

{{fields:AD98}}

**The Corrected Data field (36–64)** holds only what's changing — for C01 the right account number, for C02 the right routing number. Change codes that correct several things at once put them side by side in this field; check your bank's specification for the exact arrangement.

## A file is only half the picture

Sending, returning and correcting payments involves timing, liability and operational rules that sit outside the file format. Those are governed by the Nacha Operating Rules and each bank's agreements, and should be confirmed with qualified Nacha experts (for example, Accredited ACH Professionals).
