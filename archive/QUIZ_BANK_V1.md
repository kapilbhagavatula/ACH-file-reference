# Quiz bank (archived from course v1)

Archived 2026-11-26 from the first interactive course page (Nov 24, 2026) so no earlier work is lost. Each answer is marked; explanations are as written then. Authority: illustrative teaching material based on the sources in SOURCE_REGISTER.md; not independently re-verified.

## Module 1 — Foundations

1. How many characters long is every record in a Nacha file?
   - 80
   - **94** ✓
   - 100
   - It depends on the record type
   - Why: Every record is fixed-width at exactly 94 characters. That's why the File Header's Record Size field always says 094.

2. How should a numeric field be formatted?
   - Left-justified, space-filled
   - **Right-justified, zero-filled, unsigned** ✓
   - With a decimal point for cents
   - Signed, so debits are negative
   - Why: Numeric fields are unsigned, right-justified and zero-filled. Debit vs credit comes from the transaction code, never a sign.

3. A file has 14 records, File Control included. How many padding records does it need?
   - 0
   - 4
   - **6** ✓
   - 10
   - Why: The total must be a multiple of 10. The next multiple after 14 is 20, so add 6 lines of all 9s.

4. Who is the RDFI?
   - The bank that sends the file into the network
   - **The bank holding the Receiver's account** ✓
   - The Federal Reserve
   - The Originator's payment processor
   - Why: RDFI is the Receiving Depository Financial Institution: the Receiver's bank, which posts the entry.

## Module 2 — File Header

1. What sits in File Header positions 4–13?
   - Immediate Origin
   - **Immediate Destination** ✓
   - File Creation Date
   - Company Identification
   - Why: Positions 4–13 hold the Immediate Destination: a blank and the 9-digit routing number of whoever receives the file.

2. What is the File ID Modifier for?
   - It marks the file as a test
   - **It tells apart files from the same origin to the same destination on the same date** ✓
   - It shows the file format version
   - It counts the batches
   - Why: Send two files on one day to the same destination and the second needs a different modifier (A, then B…), or it can look like a duplicate.

3. Which set of File Header values never changes?
   - **Priority 01, Record Size 094, Blocking Factor 10, Format Code 1** ✓
   - Creation Date, Creation Time, File ID Modifier
   - Destination Name, Origin Name, Reference Code
   - Immediate Destination and Immediate Origin
   - Why: Those four are fixed constants. With Record Type 1 they're why every file starts with "101".

4. How is Immediate Destination formatted?
   - 9 digits followed by a blank
   - **A blank followed by the 9-digit routing number** ✓
   - The 8-digit routing number without the check digit
   - The 10-digit Company ID
   - Why: The field is 10 positions but a routing number is 9 digits, so a leading blank fills position 4.

## Module 3 — Batch Header

1. A batch header says Service Class Code 225. What can the batch contain?
   - Credits only
   - **Debits only** ✓
   - Mixed debits and credits
   - Returns only
   - Why: 200 = mixed, 220 = credits only, 225 = debits only.

2. Two entries can share a batch only if they share…
   - the same SEC code only
   - the same RDFI
   - **the same SEC code, Effective Entry Date, Company ID and Company Entry Description** ✓
   - the same transaction code
   - Why: Change any of those four and you need a new batch.

3. Who fills in the Settlement Date in positions 76–78?
   - The Originator
   - The ODFI
   - **The ACH Operator** ✓
   - The RDFI
   - Why: You leave it blank. The ACH Operator inserts a Julian day for when settlement actually happens.

4. A PPD credit pays an employee's sales commission. What Company Entry Description does it need?
   - Anything the Originator wants
   - **PAYROLL** ✓
   - COMMISSION
   - BONUS
   - Why: Commissions, tips and bonuses all count as pay. Since March 20, 2026 these PPD credits must say PAYROLL in the first 7 characters.

5. A consumer signs up online for a gym membership paid by recurring WEB debit. Must the batch say PURCHASE?
   - Yes, every WEB debit says PURCHASE
   - **No, gym memberships are expressly left out** ✓
   - Only for the first payment
   - Only if the amount is over $100
   - Why: PURCHASE is only for online purchases of physical goods. Services and memberships, gyms included, are out.

## Module 4 — Entry Detail

1. What is transaction code 27?
   - Checking credit
   - **Checking debit** ✓
   - Savings debit
   - Checking debit prenote
   - Why: 2x = checking, and second digit 7 = live debit.

2. How is $1,234.56 written in the 10-position Amount field?
   - 1234.56   
   - 0001234.56
   - **0000123456** ✓
   - 123456    
   - Why: Cents, no decimal point, right-justified and zero-filled: 0000123456.

3. What does a trace number contain?
   - The RDFI's routing number + account number
   - **The ODFI's 8-digit routing identifier + a 7-digit sequence** ✓
   - The Company ID + batch number
   - A random 15-digit number
   - Why: The first 8 digits match Batch Header positions 80–87; the last 7 are an ascending sequence.

4. What is transaction code 33?
   - **Savings credit prenote** ✓
   - Savings debit
   - Checking credit prenote
   - Savings return
   - Why: 3x = savings; second digit 3 = credit prenote.

5. The RDFI routing number is 091000019. What goes in positions 4–11 and 12?
   - 091000019 and blank
   - **09100001 and 9** ✓
   - 91000019 and 0
   - 0910000 and 19
   - Why: The first 8 digits go in Receiving DFI Identification and the 9th, the check digit, goes alone in position 12.

## Module 5 — PPD, CCD, WEB, CIE

1. An employer deposits wages into an employee's personal checking account. Which SEC code?
   - CCD
   - **PPD** ✓
   - WEB
   - CIE
   - Why: Consumer receiver with prior arrangement: PPD, with PAYROLL as the description.

2. A consumer uses their bank's online bill pay to pay the electric company. Which SEC code?
   - PPD
   - WEB
   - **CIE** ✓
   - CCD
   - Why: The consumer started a credit through a bill-payment service provider to a biller. That's CIE.

3. In a CIE entry, what is in positions 40–54?
   - Individual Identification Number (15)
   - **Individual Name (15)** ✓
   - Payment Type Code
   - Check Serial Number
   - Why: CIE swaps the PPD layout: Name is 40–54 (15 characters), and the 22-character Individual ID moves to 55–76.

4. What do positions 77–78 hold in a WEB entry?
   - Discretionary Data
   - **Payment Type Code (R or S)** ✓
   - Addenda count
   - Terminal state
   - Why: WEB and TEL replace Discretionary Data with the Payment Type Code: R recurring, S single.

5. Which of these SEC codes is credit-only?
   - PPD
   - CCD
   - WEB
   - **CIE** ✓
   - Why: CIE entries are always credits to the biller.

6. What authorizes a CCD debit?
   - A recorded phone call
   - **An agreement between the Originator and the business Receiver** ✓
   - Nothing; CCD needs no authorization
   - A signed paper check
   - Why: Corporate entries rest on an agreement between the Originator and the Receiver.

## Module 6 — Addenda, returns, NOCs

1. How many addenda records can a PPD, CCD, WEB or CIE entry have?
   - None
   - **At most 1** ✓
   - Up to 9
   - Up to 9,999
   - Why: One 05 addenda at most. CTX allows up to 9,999.

2. What goes in addenda positions 88–94?
   - The full trace number
   - **The last 7 digits of the related entry's trace number** ✓
   - The batch number
   - The addenda count
   - Why: The Entry Detail Sequence Number ties the addenda to its entry: the last 7 digits of the entry's trace number.

3. Which addenda type code does a Notification of Change carry?
   - 05
   - 02
   - **98** ✓
   - 99
   - Why: 98 is the NOC addenda (SEC code COR); 99 is the return addenda.

4. A consumer says they never authorized a debit. Which return code, and roughly how long does the RDFI have?
   - R01, 2 banking days
   - **R10, 60 calendar days** ✓
   - R29, 2 banking days
   - R03, 60 calendar days
   - Why: R10 means the customer says the debit wasn't authorized, and the extended 60-day window applies. R29 is the business version.

## Module 7 — Controls and padding

1. How is the Entry Hash calculated?
   - Sum of all amounts
   - **Sum of the 8-digit Receiving DFI IDs of every entry, keeping the rightmost 10 digits** ✓
   - Sum of the account numbers
   - A cryptographic hash of the batch
   - Why: Add up positions 4–11 of every type 6 record; if the total runs over 10 digits, keep the rightmost 10.

2. What does the Batch Control Entry/Addenda Count include?
   - All records in the batch
   - Only type 6 records
   - **Type 6 and type 7 records in the batch** ✓
   - Headers and controls
   - Why: Entries and addenda only; the type 5 and type 8 records don't count.

3. A file has 14 records before padding. What is its Block Count?
   - 1
   - **2** ✓
   - 14
   - 20
   - Why: With 6 padding lines that makes 20 records, or 2 blocks of 10.

4. What fills File Control positions 56–94?
   - The Message Authentication Code
   - **Blanks (reserved)** ✓
   - The company name
   - 9s
   - Why: Positions 56–94 are reserved and blank-filled.

## Module 8 — SEC codes built differently

1. Which SEC code allows up to 9,999 addenda per entry?
   - CCD
   - **CTX** ✓
   - IAT
   - PPD
   - Why: CTX carries full X12 remittance, such as an 820, across as many as 9,999 addenda.

2. How many mandatory addenda does every IAT entry carry?
   - 1
   - 5
   - **7** ✓
   - 12
   - Why: Types 10–16 are mandatory, for 7. Optional 17 and 18 records bring the most to 12.

3. Which SEC codes use the 02 addenda?
   - ARC, BOC, POP
   - **POS, SHR, MTE** ✓
   - CTX, CCD
   - ENR, DNE
   - Why: The card-based codes carry terminal and card details in a 02 addenda.

4. Can an IAT entry be sent as Same Day ACH?
   - Yes, if it's under $1M
   - **No, IAT isn't eligible** ✓
   - Only credits
   - Only to Canada
   - Why: Same Day ACH excludes IAT.

5. In ARC, BOC and POP entries, what fills positions 40–54?
   - Individual Name
   - **Check Serial Number** ✓
   - Payment Type Code
   - Foreign account number
   - Why: Check conversion codes carry the source check's serial number there. POP also fits terminal city and state into that space.

## Final exam

1. A record begins "622". What is it?
   - Batch header, credits
   - **Entry detail, checking credit** ✓
   - Entry detail, savings debit
   - Addenda
   - Why: 6 = Entry Detail, then transaction code 22 = checking credit.

2. A record begins "5225". What is it?
   - **Batch header for a debits-only batch** ✓
   - Entry detail, checking debit
   - Batch control, mixed
   - File header
   - Why: 5 = Batch Header, then Service Class Code 225 = debits only.

3. A business pays one vendor invoice and wants to send one line of remittance. Best fit?
   - PPD with addenda
   - **CCD with one 05 addenda (CCD+)** ✓
   - CTX with 9,999 addenda
   - IAT
   - Why: One line of remittance fits in CCD+'s single 80-character addenda.

4. A buyer's payment settles 60 invoices and the vendor wants an X12 820. Best fit?
   - CCD+
   - **CTX** ✓
   - WEB
   - CIE
   - Why: Many invoices in a full X12 set means CTX.

5. What amount does a prenote carry?
   - $0.01
   - The amount of the first live entry
   - **Zero** ✓
   - $1.00
   - Why: Prenotes are zero-dollar entries that test routing and account details.

6. What is the Same Day ACH limit per entry?
   - $100,000
   - $500,000
   - **$1,000,000** ✓
   - No limit
   - Why: Each Same Day entry must be $1,000,000 or less.

7. Which positions hold the Company Entry Description?
   - 41–50
   - 51–53
   - **54–63** ✓
   - 64–69
   - Why: 54–63, 10 characters. 41–50 is Company ID, 51–53 the SEC code, 64–69 the descriptive date.

8. What does a CIE entry carry in positions 55–76?
   - Biller name
   - **The consumer's 22-character ID with the biller** ✓
   - Payment type code
   - Trace number
   - Why: CIE puts the Individual Identification Number, often the account number on the consumer's bill, in 55–76.

9. You already sent file modifier "A" today and need to send another file to the same ODFI. Which modifier?
   - A
   - **B** ✓
   - 1
   - Leave it blank
   - Why: Use the next value. Reusing A can make the file look like a duplicate.

10. What makes a file "balanced"?
   - Batches with equal entry counts
   - **An offsetting entry to the Originator's settlement account, so debits equal credits** ✓
   - A correct entry hash
   - Padding to a multiple of 10
   - Why: A balanced file carries its own offset entry. Unbalanced files leave that to the ODFI.

11. An online store's WEB debit for a pair of shoes, authorized at checkout. Required Company Entry Description?
   - WEB PAY
   - ECOMMERCE
   - **PURCHASE** ✓
   - Anything the Originator chooses
   - Why: Online purchases of physical goods must say PURCHASE (since March 20, 2026).

12. The batch hash in your file is 12 digits long. What goes in the 10-digit field?
   - The leftmost 10 digits
   - **The rightmost 10 digits** ✓
   - The file is rejected
   - Nine 9s
   - Why: Hash totals keep the rightmost 10 digits. Overflow is expected, not an error.
