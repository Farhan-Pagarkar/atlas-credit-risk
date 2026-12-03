
# ATLAS — Referential Integrity Findings

## 1. Scope

Dataset: Home Credit Default Risk

Validation was performed against the downloaded training,
testing, historical credit and repayment tables.

Application identifiers were checked against the union
of application_train and application_test.

## 2. Validated relationships

| Child | Parent | Key | Result |
|---|---|---|---|
| bureau | application | SK_ID_CURR | PASS |
| previous_application | application | SK_ID_CURR | PASS |
| bureau_balance | bureau | SK_ID_BUREAU | REVIEW |
| POS_CASH_balance | previous_application | SK_ID_PREV | REVIEW |
| credit_card_balance | previous_application | SK_ID_PREV | REVIEW |
| installments_payments | previous_application | SK_ID_PREV | REVIEW |

## 3. Unmatched references

| Table | Distinct missing IDs | Unmatched rows |
|---|---:|---:|
| bureau_balance | 43,041 | 3,120,184 |
| POS_CASH_balance | 37,422 | 340,561 |
| credit_card_balance | 11,372 | 1,082,816 |
| installments_payments | 38,847 | 1,250,826 |

## 4. Applicant consistency

Among records whose SK_ID_PREV is absent from
previous_application:

| Table | Distinct orphan applicants | Missing application IDs |
|---|---:|---:|
| POS_CASH_balance | 33,530 | 0 |
| credit_card_balance | 11,368 | 0 |
| installments_payments | 35,227 | 0 |

No applicant mismatches were detected among records
whose previous-loan IDs were present in the parent table.

## 5. Installment payment findings

- Total records: 13,605,401.
- The tested natural key combinations were not unique.
- 2,905 records have both DAYS_ENTRY_PAYMENT and
  AMT_PAYMENT missing.
- These two columns contain nulls on exactly the same records.
- Repeated payment-key combinations must not automatically
  be treated as duplicate records.

## 6. ATLAS handling policy

1. Preserve all source records in Bronze.
2. Do not delete records with missing parent references.
3. Record referential integrity violations as quality findings.
4. Use SK_ID_CURR for applicant-level relationships where validated.
5. Do not invent missing previous-application or bureau records.
6. Do not attach bureau-balance records to applicants when
   their bureau account relationship cannot be established.
7. Investigate and handle unmatched relationships during
   Silver transformations.
8. Preserve null payment information.

## 7. Limitations

These checks establish identifier uniqueness and relationship
consistency within the downloaded competition extract.

They do not establish the completeness or correctness of the
original financial institution records.
