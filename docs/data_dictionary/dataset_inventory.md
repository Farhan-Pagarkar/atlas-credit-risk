
# ATLAS — Home Credit Dataset Inventory

## 1. Source

- Dataset: Home Credit Default Risk
- Provider: Home Credit Group / Kaggle
- Source: https://www.kaggle.com/competitions/home-credit-default-risk/data
- Format: CSV
- Purpose: Credit repayment difficulty prediction

## 2. Logical tables

| Table | Grain | Relationship / expected row key |
|---|---|---|
| application_train | One row per current application | SK_ID_CURR |
| application_test | One row per current application | SK_ID_CURR |
| bureau | One row per external credit account | SK_ID_BUREAU |
| bureau_balance | One row per bureau account per month | SK_ID_BUREAU, MONTHS_BALANCE |
| previous_application | One row per previous application | SK_ID_PREV |
| POS_CASH_balance | One row per previous loan per month | SK_ID_PREV, MONTHS_BALANCE |
| credit_card_balance | One row per previous card per month | SK_ID_PREV, MONTHS_BALANCE |
| installments_payments | One row per installment payment record | SK_ID_PREV (relationship key; not unique per row) |

## 3. Relationship keys

- application -> bureau: SK_ID_CURR
- bureau -> bureau_balance: SK_ID_BUREAU
- application -> previous_application: SK_ID_CURR
- previous_application -> POS_CASH_balance: SK_ID_PREV
- previous_application -> credit_card_balance: SK_ID_PREV
- previous_application -> installments_payments: SK_ID_PREV

## 4. Planned processing

- Bronze: Preserve the original source records and ingestion metadata.
- Silver: Validate, clean and standardize individual source tables.
- Gold: Create applicant-level, repayment-level and portfolio-level analytical tables.

## 5. Data quality checks

- Verify expected columns and data types.
- Check primary-key uniqueness where applicable.
- Check null values and duplicate records.
- Validate foreign-key relationships.
- Record row counts before and after transformations.
- Prevent row multiplication during joins.

## 6. Important modelling constraint

TARGET is a dataset-provided competition label. It must not be used as an input feature.
It must be kept separate from the features used for model training.
