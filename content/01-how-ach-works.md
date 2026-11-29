# How an ACH payment moves

An ACH payment is an instruction that travels in a file from the Originator's bank, through an ACH Operator, to the Receiver's bank. Every rule in a Nacha file exists to make that journey safe, traceable and reconcilable.

## The five participants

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

> **Credit and debit are named from the Receiver's side.** A credit puts money into the Receiver's account; a debit takes money out. That is why a payroll file is a "credit file" even though the employer's money leaves its account. The transaction code on each entry always describes the Receiver's account: `22` means "credit the Receiver's checking account". {PUB}

## One hop at a time

An ODFI does not send a payment directly to each receiving bank. It sends one file to its ACH Operator, and the Operator reads the receiving bank's routing number on every entry, sorts entries from all incoming files, and builds new files for each RDFI. So a bank that consolidates millions of customer payments into a file doesn't need a separate file per destination: the File Header addresses the Operator, and each entry carries its own destination. (More in [File Header](#guide-03-file-header).)

## When files move: the processing day

The processing schedule is set by the ACH Operators, not by the Nacha Rules. {PUB} An ODFI can transmit throughout the Operator's banking day; the **deadlines** decide which processing run a file makes.

FedACH's same-day schedule: {FED}

| Send by (ET) | Delivered to RDFIs (target) | Settles |
| --- | --- | --- |
| 10:30 a.m. | 12:00 noon | 1:00 p.m., same day |
| 2:45 p.m. | 4:00 p.m. | 5:00 p.m., same day |
| 4:45 p.m. | 5:30 p.m. | 6:00 p.m., same day |

Future-dated (next-day) entries use the same deadlines and settle at 8:30 a.m. ET on the effective date. The Fed's banking day for receiving ACH files runs from 3:00 a.m. ET to 2:59 a.m. ET the next calendar day.

> **Same Day ACH.** An entry settles the same day only if it arrives by a same-day deadline and its effective entry date is today. IAT and ENR entries, and entries over $1,000,000, are not eligible. Same-day files released after the last same-day deadline are processed as next-day items. Returns can use the same-day windows too. {FED}

> **In practice.** A bank sending many files a day needs a different File ID Modifier for each file with the same origin, destination and creation date. With A–Z and 0–9 that is 36 files a day, which is the practical ceiling to design around. {REC}
