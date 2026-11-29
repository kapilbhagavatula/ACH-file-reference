# Controls: Batch Control, File Control and padding

Control records are checksums written in plain text. Whoever receives a file recounts the entries, re-adds the dollars and recomputes the hash; if anything disagrees, the batch or the whole file is rejected. They are how a single dropped, duplicated or altered record gets caught. {PUB}

## Batch Control (type 8)

{{sample:batch_control}}

{{fields:BC}}

This control closes batch 1 of the sample file: 2 entries plus 1 addenda (`000003`), a hash of `0016400003`, no debits and $4,437.75 of credits. It repeats the header's Service Class Code, Company ID, ODFI ID and Batch Number so it can be matched to its header; the Company Entry Description appears only in the header.

## File Control (type 9)

{{sample:file_control}}

{{fields:FC}}

## The Entry Hash

Add up the 8-digit **Receiving DFI Identification** (Entry Detail 4–11) of every entry — not addenda — and keep the **rightmost 10 digits**. The file's hash is the sum of the batch hashes, truncated the same way.

| Entry | SEC | RDFI ID |
| --- | --- | --- |
| Maria Garcia | PPD | 09100001 |
| James Okafor | PPD | 07300002 |
| Northwind Supply | CCD | 05300003 |
| Priya Shah | WEB | 04400004 |
| **File hash** | | **26100010 → `0026100010`** |

Overflow is normal: a 12-digit sum such as `123456789012` becomes `3456789012`. Summing routing numbers is a cheap way to catch a dropped, duplicated or misrouted entry — change any entry's RDFI and the hash changes.

## What gets counted where

| Count | Includes | Excludes |
| --- | --- | --- |
| Entry/Addenda Count | Type 6 and type 7 records | Headers, controls, padding |
| Debit and credit totals | Amounts in cents, by transaction-code side (Receiver's view); prenotes add $0 | — |
| Block Count | **Every** line, padding included, ÷ 10 | — |

A file with 23 records before padding becomes 30 lines: Block Count `000003` (blocks of 10, not lines). Padding goes **after** the File Control, so the padding is worked out first and the Block Count written afterwards.

## Balanced and unbalanced files

- **Unbalanced** (most common for corporate files): only the Originator's payments are in the file; the ODFI books the offsetting entry to the Originator's account internally.
- **Balanced:** the offset is an entry **inside** the file — for example, a payroll file ending with a `27` debit to the employer's own account equal to all the credits — so total debits equal total credits. For that one entry the employer is the Receiver.

The ODFI decides which it accepts. {REC}
