# 08 — Requirements Studio: templates and worked example

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

How to turn this knowledge base into developer-ready requirements. Every generated document must keep traceability to field IDs (e.g. `BH-07`), batching rules (`BAT-###`) and validation rules (`VR-###`), and must label each statement's authority.

## 1. Before writing: gather inputs, never invent them

Ask for these when they aren't given. List any that remain unanswered under **Open decisions**; do not fill them with guesses.

| # | Input | Why it matters |
| --- | --- | --- |
| I1 | Direction: outbound (ODFI) or inbound (RDFI)? | Different steps and rules (07) |
| I2 | Layer: interbank Nacha file, customer upload format, or internal processing? | Only the interbank layer is defined by Nacha |
| I3 | SEC codes in scope | Drives layouts, addenda rules, authorization rules |
| I4 | Debit, credit or both; prenotes; zero-dollar remittance? | Service Class and transaction codes |
| I5 | Single or multiple Originators per file | Batching and file consolidation |
| I6 | Same Day ACH in scope? | Effective date logic, $1M limit, IAT exclusion |
| I7 | Balanced or unbalanced files | Offset entries and totals |
| I8 | File schedule: files per day, cutoffs, Operator (FedACH/EPN) | File ID Modifier, windows |
| I9 | Error handling policy: reject file, reject batch, or repair | Institution policy, not Nacha |
| I10 | Volumes (entries per day) | Trace-number sequence capacity (9,999,999 per ODFI ID), performance |
| I11 | Addenda use (none, 05 free text, X12, TXP) | Addenda rules and parsing |
| I12 | Who approves: AAP/compliance reviewer | Sign-off |

## 2. ID conventions

| Prefix | Artifact |
| --- | --- |
| BUS-### | Business requirement |
| FR-### | Functional requirement |
| FS-### | Field-level specification row |
| ERR-### | Error scenario |
| AC-### | Acceptance criterion |
| TC-### | Test case (type: positive / negative / boundary) |
| A-### / D-### | Assumption / open decision |
| Knowledge IDs | Field `FH-03`…; rule `BAT-###`, `VR-###`; SEC code `PPD`… |

## 3. Templates

### Business requirement
```
BUS-001  <outcome the business needs>
Rationale: <why>   Scope: <in/out>   Authority: <PUB/RULES/REC/Institution>   Trace: <BAT/VR/field IDs>
```

### Functional requirement
```
FR-001  The system shall <behaviour> when <condition>.
Inputs: …  Outputs: …  Rules: BAT-001, VR-010  Fields: BH-07, BC-03
Authority: PUB (Nacha) | REC (engineering) | Institution policy
```

### Field-level specification
| FS ID | Field ID | Field | Pos | Len | Type | Source of value | Transformation / default | Validation | Authority |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FS-001 | BH-07 | Company Entry Description | 54–63 | 10 | A | Originator setup | Uppercase, left-justify, pad spaces; PAYROLL for wage credits | VR-022 | PUB |

### Error scenario
| ERR ID | Condition | Detected by | Rule | Outcome (policy) | User/ops message |
| --- | --- | --- | --- | --- | --- |

### Acceptance criterion (Gherkin)
```
AC-001  (traces FR-001, BAT-001)
Given <state>
When  <action>
Then  <observable result>
And   <control-total / field result>
```

### Test case
| TC ID | Type | Traces | Preconditions | Input | Steps | Expected result |
| --- | --- | --- | --- | --- | --- | --- |

### Traceability matrix
| Requirement | Knowledge refs | Authority | AC | Tests |
| --- | --- | --- | --- | --- |

### Output footer (always include)
> Directional draft based on publicly available Nacha information (incl. the Nacha ACH Guide for Developers). Items marked RULES need authorized verification. Must be reviewed and approved by a Nacha expert (e.g., an AAP) and the institution's compliance owner before use.

## 4. Worked example — outbound ACH file batching capability

**Context (illustrative):** an ODFI builds interbank Nacha files from approved origination instructions for many Originators. In scope: PPD, CCD, WEB; credits and debits; no Same Day; unbalanced files. Inputs I8–I10 are open.

### Business requirements
| ID | Requirement | Authority | Trace |
| --- | --- | --- | --- |
| BUS-001 | Approved origination instructions are grouped into compliant Nacha batches and files without manual intervention. | REC | BAT-001…BAT-011 |
| BUS-002 | Every generated file passes Nacha structural validation before submission. | PUB | VR-001…VR-017 |
| BUS-003 | Every entry can be traced from instruction to file, batch and trace number. | REC | ED_PPD_CCD-11 |

### Functional requirements
| ID | Requirement | Authority | Trace |
| --- | --- | --- | --- |
| FR-001 | Group entries into one batch per unique combination of SEC code, Effective Entry Date, Company Identification and Company Entry Description. | PUB | BAT-001, BH-06, BH-09, BH-05, BH-07 |
| FR-002 | Set Service Class Code to 220 when all entries in the batch are credit-side, 225 when all are debit-side, and 200 when mixed (or split, per D-002). | PUB + D-002 | BAT-003, BAT-004, BH-02 |
| FR-003 | Number batches sequentially from 1 within each file and repeat the number in the Batch Control. | PUB | BAT-006, BH-13, BC-11 |
| FR-004 | Assign trace numbers = ODFI ID (BH-12) + 7-digit sequence, unique and ascending within the batch; continue the sequence across batches in the file. | PUB + REC | BAT-010, VR-006 |
| FR-005 | Generate Batch Control: Entry/Addenda Count, Entry Hash (rightmost 10), debit and credit totals, and repeated header fields. | PUB | BAT-007, BAT-008, BC-03…BC-06 |
| FR-006 | Generate File Control and pad with all-9 records to a multiple of 10. | PUB | BAT-009, BAT-011, FC-02…FC-07 |
| FR-007 | Assign a File ID Modifier not yet used for the same origin, destination and creation date. | PUB + FED | FH-07, VR-024 |
| FR-008 | Use the entry layout for the batch's SEC code (WEB Payment Type Code in 77–78). | PUB | VR-018, ED_WEB_TEL-09 |
| FR-009 | Run VR-001…VR-021 on the completed file; block submission on any failure (policy D-003). | PUB + D-003 | VR-001…VR-021 |

### Field-level specifications (excerpt)
| FS ID | Field ID | Field | Pos | Len | Value / rule |
| --- | --- | --- | --- | --- | --- |
| FS-001 | BH-02 | Service Class Code | 2–4 | 3 | Derived per FR-002 |
| FS-002 | BH-05 | Company Identification | 41–50 | 10 | From Originator profile; left-justified |
| FS-003 | BH-07 | Company Entry Description | 54–63 | 10 | From instruction; PAYROLL / PURCHASE where required |
| FS-004 | BH-09 | Effective Entry Date | 70–75 | 6 | YYMMDD; must be a banking day |
| FS-005 | BH-10 | Settlement Date | 76–78 | 3 | Spaces (Operator inserts) |
| FS-006 | BC-04 | Entry Hash | 11–20 | 10 | Σ ED_PPD_CCD-03 (4–11), rightmost 10, zero-filled |
| FS-007 | FC-03 | Block Count | 8–13 | 6 | Total lines incl. padding ÷ 10 |

### Error scenarios
| ID | Condition | Rule | Outcome (policy) |
| --- | --- | --- | --- |
| ERR-001 | A debit-side code lands in a 220 batch | VR-020 | Regenerate batch; alert ops |
| ERR-002 | Batch Control count ≠ actual 6+7 records | VR-010 | Block file |
| ERR-003 | File Control hash ≠ Σ batch hashes | VR-015 | Block file |
| ERR-004 | Line not 94 characters | VR-001 | Block file |
| ERR-005 | File ID Modifiers exhausted for the day (36) | VR-024 | Hold and alert (D-001) |

### Acceptance criteria
```
AC-001 (FR-001, BAT-001)
Given 3 approved PPD credits for Company ID 1123456789 with description PAYROLL and effective date 261127
And   1 approved PPD credit for the same Company ID with description PAYROLL and effective date 261130
When  the file is generated
Then  the file contains 2 batches
And   batch 1 has 3 entries with Effective Entry Date 261127
And   batch 2 has 1 entry with Effective Entry Date 261130

AC-002 (FR-002, BAT-003)
Given a batch containing only transaction codes 22 and 32
When  the Batch Header is generated
Then  Service Class Code (BH-02) is 220
And   the Batch Control Service Class Code (BC-02) is 220

AC-003 (FR-005, BAT-008)
Given a batch with RDFI IDs 09100001, 09100001, 02100002 and one 05 addenda
When  the Batch Control is generated
Then  Entry/Addenda Count (BC-03) is 000004
And   Entry Hash (BC-04) is 0020300004

AC-004 (FR-006, BAT-011)
Given a file with 14 records including the File Control
When  the file is finalized
Then  6 all-9 padding records follow the File Control
And   Block Count (FC-03) is 000002
```

### Test cases
| TC | Type | Traces | Input | Expected |
| --- | --- | --- | --- | --- |
| TC-001 | Positive | FR-001 | Scenario 1 (05) | 1 batch, validation clean |
| TC-002 | Positive | FR-001 | Scenario 3 (05) | 2 batches split by effective date |
| TC-003 | Positive | FR-001, BAT-005 | Scenario 4 (05) | 3 batches, one per Originator |
| TC-004 | Negative | FR-002, VR-020 | Scenario 9 (05) | Generation rejects or splits; never emits 220 with a 27 |
| TC-005 | Negative | FR-009, VR-010/011 | Scenario 10 (05) | File blocked with VR-010 and VR-011 |
| TC-006 | Boundary | FR-006 | File of exactly 10 records | No padding; Block Count 000001 |
| TC-007 | Boundary | FR-006 | File of 11 records | 9 padding lines; Block Count 000002 |
| TC-008 | Boundary | FR-005 | Hash sum > 10 digits | Rightmost 10 digits kept |
| TC-009 | Boundary | FR-004 | Sequence reaches 9999999 | Behaviour per D-004 (not defined by this reference) |
| TC-010 | Negative | FR-007 | 37th file same day, same origin/destination | Behaviour per D-001 |

### Assumptions and open decisions
| ID | Item | Owner |
| --- | --- | --- |
| A-001 | Interbank Nacha layer only; customer upload format out of scope | Product |
| D-001 | What happens when File ID Modifiers are exhausted? | Operations |
| D-002 | Mixed batches as 200, or always split 220/225? | ODFI policy |
| D-003 | Reject file vs reject batch on validation failure | Operations / risk |
| D-004 | Trace sequence reset (daily?) and capacity handling | Engineering / ops |
| D-005 | AAP / compliance approver | Compliance |

> Directional draft based on publicly available Nacha information (incl. the Nacha ACH Guide for Developers). Items marked RULES need authorized verification. Must be reviewed and approved by a Nacha expert (e.g., an AAP) and the institution's compliance owner before use.
