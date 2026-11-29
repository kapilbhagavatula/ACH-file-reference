# Anatomy of a Nacha file

A Nacha file is plain fixed-width ASCII text. Every line — a **record** — is exactly 94 characters, and the first character says which kind of record it is. There are no delimiters: every field is found purely by its position. {PUB}

## Six record types, in a fixed order

```
1  File Header
5    Batch Header       ┐
6      Entry Detail     │  repeated for each batch
7      Addenda (opt.)   │
8    Batch Control      ┘
9  File Control
9999…9999  padding
```

| Type | Record | How many | Job |
| --- | --- | --- | --- |
| 1 | File Header | One per file | Who sent the file, to whom, when |
| 5 | Company/Batch Header | One per batch | The Originator, SEC code, purpose and intended settlement date shared by the batch |
| 6 | Entry Detail | One per payment | Receiver's bank and account, amount, direction, trace number |
| 7 | Addenda | Zero or more per entry | Extra information about the entry directly above it |
| 8 | Company/Batch Control | One per batch | Counts, hash and totals that prove the batch is intact |
| 9 | File Control | One per file | The same proof for the whole file |

Every header has a matching control record, like opening and closing tags. A file can hold many batches from many Originators, and a batch can hold many entries.

{{sample:full_file}}

## Four formatting rules that apply everywhere

1. **Numeric fields** are unsigned, right-justified and zero-filled. $25.00 in a 10-position amount is `0000002500` — no decimal point, no comma, no minus sign. Debit or credit comes from the transaction code, never a sign.
2. **Alphanumeric fields** are left-justified and filled with spaces on the right: `ACME CORP` in 16 positions is `ACME CORP·······`.
3. **Code fields** use uppercase only.
4. **Blocking:** the total number of records must be a multiple of 10. {PUB}

> **Watch out: account numbers are alphanumeric.** The DFI Account Number (Entry Detail 13–29) is never zero-filled. A 4-digit account `1234` is written `1234` followed by 13 spaces. Adding leading zeros can turn it into a different number the receiving bank doesn't recognize, leading to an R03/R04 return or a change notice. Enter the number exactly as the bank issued it — including any leading zeros that are genuinely part of it — and pad with spaces. {PUB}

{{sample:short_account}}

## Blocking and padding

Records are counted in blocks of ten. If the file doesn't end on a multiple of ten, lines of 94 nines are added **after** the File Control record — never between batches — until it does.

- Every record counts toward the multiple: File Header and File Control included.
- A file already at 10, 20, 30… lines gets no padding; the most ever added is nine lines.
- The File Control's **Block Count** includes the padding (total lines ÷ 10), so the padding is worked out first and the Block Count written afterwards.
- Padding is never included in **Entry/Addenda Count**.

> **How parsers tell them apart.** The File Control and the padding both start with `9`. The File Control carries a batch count right after its 9 (`9000003…`); padding is nines from position 1 to 94. The first type-9 record is the File Control; any all-9 lines after it are filler. {PUB}

> **Ask your bank.** Whether each record ends with a line break (CR/LF) after its 94 characters, and how strictly blocking is enforced on files it receives, are set in each ODFI's file specification. {REC}
