# 07 — ODFI and RDFI perspectives

> DISCLAIMER: Directional reference built from publicly available information about Nacha specifications, including the Nacha ACH Guide for Developers. Not legal, compliance or Nacha-certified advice. Validate with Nacha experts (e.g., Accredited ACH Professionals, AAPs) and your institution before use. The author accepts no responsibility for use of this material.

Three layers must never be confused:

| Layer | What it is | Who defines it |
| --- | --- | --- |
| Interbank ACH format | The 94-character Nacha file exchanged between ODFI, ACH Operator and RDFI | Nacha (PUB / RULES) |
| Customer file format | What an Originator sends its bank: often Nacha, sometimes CSV, XML, API, or a bank-specific layout | Each institution (institution policy) |
| Internal processing | How a bank stages, risk-checks, batches, schedules and posts | Each institution (internal design) |

Requirements should always state which layer they are about. This reference covers the first layer; anything about the other two is an assumption to confirm with the institution.

## ODFI — outbound

| Step | What happens | Key fields / rules | Authority |
| --- | --- | --- | --- |
| 1. Receive origination | Customer file, online banking, or API instructions arrive | Customer format is institution-specific | Institution |
| 2. Validate and risk-check | Format, limits, exposure, fraud screening (WEB debits need account validation on first use) | VR-001…VR-021; Originator limits | PUB + institution |
| 3. Group into batches | One batch per SEC code + Effective Entry Date + Company ID + Company Entry Description | BAT-001…BAT-005 | PUB |
| 4. Assign trace numbers | ODFI 8-digit ID + 7-digit sequence; unique, ascending within batch | ED_PPD_CCD-11, BAT-010 | PUB (+ REC on sequence scope) |
| 5. Build controls | Batch Control and File Control counts, hash, totals | BAT-008, BAT-009 | PUB |
| 6. Build File Header and pad | Origin = sending bank, destination = ACH Operator; File ID Modifier unique per day; pad to multiple of 10 | FH, BAT-011, VR-024 | PUB + FED |
| 7. Choose window | Effective date and same-day cutoffs decide which file and Operator window | BAT-012 | PUB + institution |
| 8. Submit and reconcile | Acknowledgments, settlement, then returns and NOCs come back | Returns: AD99; NOCs: AD98 | RULES |

**Multiple-originator consolidation:** batches from many Originators go into one file; each keeps its own Batch Header. File count per day per origin/destination is limited in practice by File ID Modifier values (A–Z, 0–9 = 36). (REC)

**FedACH destination routing number:** comes from each bank's FedACH setup; never hard-code a guessed value. (FED)

## RDFI — inbound

| Step | What happens | Key fields / rules | Authority |
| --- | --- | --- | --- |
| 1. Receive file | From the ACH Operator | FH (origin = Operator) | PUB |
| 2. Parse and sequence | Check record order 1 → (5, 6/7, 8)… → 9 → padding | VR-002, VR-017 | PUB |
| 3. Validate fields | Lengths, numerics, check digits, SEC-specific layouts | VR-001, VR-004, VR-005, VR-018 | PUB |
| 4. Reconcile controls | Recompute batch and file counts, hashes, totals, block count | VR-010…VR-016 | PUB |
| 5. Interpret entries | Choose layout by SEC code; read addenda by type code | ED layouts; AD05/98/99 | PUB / RULES |
| 6. Post or exception | Match account; post; or queue for return/NOC | Institution posting rules | Institution |
| 7. Return or NOC | Return with original SEC code, return transaction code (21/26/31/36…) and AD99; NOC as COR with AD98 | Return windows; BAT-014 | RULES |

**Building a return (RDFI):** copy Company Name, Company ID, SEC code and description from the original batch; Batch Header 80–87 = the returning bank; entry RDFI field = original ODFI; same account, amount and name; addenda indicator 1; new trace from the returning bank; AD99 carries the reason code and **original** trace. (RULES)

**Invalid file or batch handling:** whether to reject the file, reject a batch, or repair is institution policy; the validation rules in 06 give typical outcomes only. (REC)
