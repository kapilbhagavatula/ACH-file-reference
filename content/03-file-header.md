# File Header (record type 1)

The File Header opens every file and works like an envelope: who the file is for, who sent it, and when it was made. It is identical for every SEC code. Because its first three characters are constants — record type `1` and priority code `01` — every Nacha file begins with `101`. {PUB}

{{sample:file_header}}

{{fields:FH}}

## Immediate Destination and Origin: one hop, not the final bank

The header addresses **the next processor**, not the payments' final banks.

- **Immediate Destination (4–13):** a blank, then the 9-digit routing number of whoever receives this file — your ODFI if you are a company sending to your bank, or the ACH Operator if you are a bank sending to the Fed. The leading blank exists because the field is 10 positions and a routing number is 9 digits. Drop it and every later field shifts one position; the file fails validation.
- **Immediate Origin (14–23):** a blank and the sender's routing number. Many ODFIs ask a company sending them a file to put its 10-character Company ID here instead — follow your ODFI's specification.

So a bank that consolidates millions of customers' payments into files throughout the day uses **its own routing number as the Origin and the ACH Operator's as the Destination** in every file, even though each entry goes to a different bank. The receiving bank of each payment is in its Entry Detail (positions 4–12); the Operator sorts entries by that field and builds new files for each RDFI, with itself as Origin.

> **The Federal Reserve's routing number.** There is no single public value to hard-code. The Fed's guides say only that the Immediate Destination must be the routing number of a Federal Reserve Bank, and the specific number is confirmed through each bank's FedACH arrangement and setup. Take it from your FedACH documentation, your ACH operations team, or positions 4–13 of a current production file. {FED}

> **Sending through a processor.** Under a FedACH "Alternate Access" arrangement, a sending point may place the originating bank's routing number in the Immediate Origin instead of its own, with each file specific to that one routing number. {FED}

## Many files a day: the File ID Modifier

Each file sent with the same origin, destination and creation date needs a different **File ID Modifier** (position 34): A, B, C … Z, then 0–9 — 36 values per day. FedACH screens incoming files for duplicates using header values (origin, destination, creation date and time, modifier) and, on its modernized platform, file totals, so a repeated modifier can get a legitimate second file held or rejected. {FED}

A bank sending seven files to the Fed in one day changes only the creation time (30–33), the modifier (34) and, optionally, its own Reference Code (87–94):

{{sample:seven_headers}}

> **What the rest of the line is.** `094`, `10` and `1` (positions 35–40) are constants telling the receiver this is a 94-character, blocked-by-10 Nacha file. The two 23-character names (41–86) are optional and space-filled — `FEDERAL RESERVE BANK` plus 3 spaces, `DIGITAL FIRST BANK` plus 5 — and a name longer than 23 characters is cut off. The Reference Code (87–94) is 8 characters for the sender's own tracking, such as an internal file sequence number; the Operator doesn't use it. {PUB}

## Common mistakes

- Missing the leading blank in Immediate Destination or Origin.
- Reusing a File ID Modifier on the same day.
- Writing the creation date as MMDDYY or YYYYMMDD instead of YYMMDD.
- Using a routing number that fails its check digit (see [Entry Detail](#guide-05-entry-detail)). `123456789`, for example, is invalid: the check digit for `12345678` is `0`.
