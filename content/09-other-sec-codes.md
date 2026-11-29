# Other SEC codes

Nacha defines 23 SEC codes. Its public developer guide calls twelve of them commonly used; the other eleven are specialized or non-monetary (the full list is defined in Nacha's public March 2025 Request for Comment). Four — PPD, CCD, WEB and CIE — are covered in detail in this reference. The other nineteen are described below by what they are for only. {PUB}

All of them share the same File Header, Batch Header (except IAT), Batch Control, File Control and padding described in this guide.

### The other commonly used codes

| Code | Name | What it's for |
| --- | --- | --- |
| ARC | Accounts Receivable Entry | A single debit that converts an eligible bill-payment check received by mail, at a lockbox, or in person |
| BOC | Back Office Conversion | A single debit based on a check taken at the point of purchase or a manned bill-payment location, converted later in back-office processing |
| CTX | Corporate Trade Exchange | Single or recurring business credits or debits that need extensive remittance: an entry can carry up to 9,999 addenda records, often used between trading partners |
| IAT | International ACH Transaction | Any entry involving a financial agency's office outside U.S. territorial jurisdiction; not eligible for Same Day ACH |
| POP | Point of Purchase | A single debit based on a check provided at a point of purchase or manned bill-payment location |
| POS | Point of Sale | A debit initiated at an electronic terminal using a merchant-issued card or access device |
| RCK | Re-presented Check Entry | A single debit that re-presents a check returned for insufficient or uncollected funds |
| TEL | Telephone-Initiated Entry | A single or recurring consumer debit authorized orally by telephone; no addenda allowed |

### Specialized and non-monetary codes

Most teams never originate these, but they turn up in files a bank receives. "Non-monetary" means the entry carries information, not money. {PUB}

| Code | Name | What it's for |
| --- | --- | --- |
| ACK | ACH Payment Acknowledgment | Optional non-monetary entry an RDFI sends to acknowledge a CCD credit |
| ADV | Automated Accounting Advice | Optional non-monetary advice from an ACH Operator giving a bank its ACH accounting information |
| ATX | Financial EDI Acknowledgment | Optional non-monetary entry an RDFI sends to acknowledge a CTX credit |
| COR | Notification of Change or Refused NOC | Automated NOC from an RDFI, or a refused NOC sent back by an ODFI — see [chapter 7](#guide-07-addenda-returns) |
| DNE | Death Notification Entry | Non-monetary notice from a federal agency to a bank that a Receiver has died |
| ENR | Automated Enrollment Entry | Non-monetary entry a bank sends to enroll an account holder with a federal agency for government payments |
| MTE | Machine Transfer Entry | Consumer deposits and withdrawals made at an ATM |
| SHR | Shared Network Transaction | Like POS, but processed through a shared network under an extra agreement between the banks |
| TRC | Check Truncation Entry | Debit for a single check under a check truncation program |
| TRX | Check Truncation Entries Exchange | Debit covering multiple checks drawn on the same bank under a check truncation program |
| XCK | Destroyed Check Entry | Debit for an eligible check that was destroyed before it could be collected |

## When to reach for one of these

- **One payment settles many invoices** and the vendor wants structured remittance → **CTX** instead of CCD.
- **A foreign financial institution is involved anywhere in the payment** — even if your ACH leg is domestic, such as a U.S. company paying a supplier abroad through its U.S. bank → **IAT**. IAT entries carry several mandatory addenda (seven to twelve per entry, per Nacha's public IAT data-element guide) with the parties' names, addresses and banks. {PUB}
- **A consumer authorizes a debit by phone** → **TEL**, not WEB.
- **A paper check is being converted into an ACH debit** → **ARC**, **BOC** or **POP**, depending on where and how the check was received; **RCK** for re-presenting a returned check.
- **A card or access device at a merchant terminal** → **POS**.

For the field layouts and rules of these codes, consult the Nacha Operating Rules or your bank's ACH file specification, and confirm with qualified Nacha experts.

The [SEC code explorer](#sec) lists all 23 side by side.
