# Entry Detail (record type 6)

The Entry Detail record is the payment itself: who gets paid, at which bank, how much, and which way the money moves. The layout below is the PPD/CCD layout; WEB and CIE rearrange three fields (see [Core SEC codes](#guide-06-core-sec-codes)). Positions 1–39 and 79–94 are the same for almost every SEC code. {PUB}

{{sample:entry_ppd}}

{{fields:ED_PPD_CCD}}

## Transaction code: account type and direction

The first digit is the account type; the second says what the entry does. Like everything in the entry, it describes the **Receiver's** account. The eight codes Originators use every day are in Nacha's public Developer Guide: {PUB}

| | Checking | Savings |
| --- | --- | --- |
| **Credit** | **22** | **32** |
| Credit prenote | 23 | 33 |
| **Debit** | **27** | **37** |
| Debit prenote | 28 | 38 |

### The complete pattern

Every transaction code follows the same two-digit logic. The full list below comes from the U.S. Treasury's Fiscal Service data registry, which is public domain, and matches the code tables banks publish for their customers. {GOV}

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

So **26** is a return or NOC for a checking debit, **43** a prenote for a general-ledger credit, **54** a zero-dollar loan credit. A few specifics: {GOV}

- **Loan accounts take credits only.** The one loan debit code, 55, is for reversing a credit sent in error; 56 is its return.
- **Zero-dollar codes (x4, x9)** carry remittance data with no money, for CCD and CTX (and IAT on the credit side). 24 and 34 are also used by ACK and ATX acknowledgments.
- **Prenote codes 23 and 33** are also used by the non-dollar DNE and ENR entries.
- **20 and 25** are reserved. **81–88** never appear in payment files: they're accounting records an ACH Operator sends banks in ADV advices.

Every code, with its meaning, is in the table on the [Codes and values](#codes) page.

## The routing number and its check digit

The RDFI's 9-digit routing number is split: the first 8 digits go in **Receiving DFI Identification** (4–11) and the 9th — the check digit — in position 12. To check it, multiply the first 8 digits by **3, 7, 1, 3, 7, 1, 3, 7**, add the results, and the check digit is whatever brings the sum up to the next multiple of 10.

| Digits | 0 | 9 | 1 | 0 | 0 | 0 | 0 | 1 | Sum |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| × weight | 3 | 7 | 1 | 3 | 7 | 1 | 3 | 7 | |
| = | 0 | 63 | 1 | 0 | 0 | 0 | 0 | 7 | **71** → check digit **9** → `091000019` |

The 8-digit part is also what the [Entry Hash](#guide-08-controls) adds up.

## Account number and amount

- **DFI Account Number (13–29):** 17 alphanumeric positions, left-justified, spaces after. Keep hyphens and genuine leading zeros exactly as the RDFI issued them; never zero-pad.
- **Amount (30–39):** cents, no decimal point. `$2,450.50` → `0000245050`. The field's maximum is $99,999,999.99; Same Day ACH separately caps entries at $1,000,000.

## Trace numbers: unique across batches

The ODFI gives every entry a 15-digit **trace number**: its 8-digit routing identifier (the Batch Header's positions 80–87) plus a 7-digit sequence. The sequence must be unique and ascend within the batch. {PUB} In practice it **keeps counting across batches** rather than restarting, so the 4th entry of batch 1 and the 4th entry of batch 2 never collide: {REC}

```
Batch 1                         Batch 2
entry 1 → 12345678 0000001      entry 1 → 12345678 0000005
entry 4 → 12345678 0000004      entry 4 → 12345678 0000008
```

- Addenda don't use up a sequence number; they repeat their entry's last 7 digits in positions 88–94.
- With a day-long counter, the third file of the day might start at `…0004501`. Every number is still unique and ascending.
- Uniqueness matters because returns and change notices identify the payment **only** by its original trace number.
- Seven digits allow 9,999,999 entries per ODFI ID; very high-volume banks reset the counter daily (and match returns on trace plus date) or spread volume across routing numbers.

## Prenotes

A prenotification is a zero-dollar entry (codes 23, 28, 33, 38) that tests the routing and account number before real money moves; if the details are wrong, nothing settles. Nacha's developer guidance: send a prenote at least three business days before the first live entry, and again whenever the account number or financial institution changes. {PUB}

> **Addenda indicator (79).** `1` if a type-7 record follows the entry, `0` if not. A mismatch is a format error, and the Batch Control's entry/addenda count won't reconcile.
