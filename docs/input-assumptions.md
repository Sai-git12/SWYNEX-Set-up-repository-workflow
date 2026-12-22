# Input Assumptions – Task 1

## 1. Project Inputs

- Original input: `practice-data.csv`
- Data dictionary: `data-dictionary.csv`
- Total records: 24
- Total fields: 5
- Data type: Synthetic practice data.

## 2. Field Definitions

| Field | Description | Unit |
|---|---|---|
| run_id | Synthetic run identifier | Text |
| stage | Fictional processing stage | Text |
| status | Fictional run status | Text |
| duration_seconds | Duration of the run | Seconds |
| version | Version identifier | Text |

## 3. Tools Used

- GitHub – Repository and branch management.
- Python 3.12 – Data validation.
- GitHub Actions – Automated validation.
- CSV – Input and working data files.

## 4. Input Assumptions

1. All five fields are required.
2. The input contains 24 synthetic records.
3. `run_id` and `version` are preserved as text.
4. `duration_seconds` must be a positive integer.
5. Missing values must be reported, not silently replaced.
6. Original input data must remain unchanged.

## 5. Initial Working File

A separate working copy named `practice-data-working.csv` is maintained.

The original input is preserved. No records or field values are intentionally changed in the initial working copy.

## 6. Validation Approach

- T01: Normal input validation.
- T02: Empty status validation.
- T03: Negative duration validation.

Expected and observed results are documented in `validation-results.md` and `validation-template.csv`.

## 7. Limitations

- Duplicate run IDs are not currently checked.
- Allowed stage and status values are not validated against a predefined list.
- This is a simulated practice project.
- No production systems or real customer data are used.
