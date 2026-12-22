# Task 1 – Validation Results

## Input File
practice-data.csv

Total records: 24

## T01 – Normal Input
- Expected: All required fields should contain valid values.
- Observed:All 24 records passed required-field and positive-duration validation.
- Result: PASS

## T02 – Missing or Empty Input
- Expected: Empty required fields should be detected.
- Test Input: Synthetic record with empty status.
- Observed: Empty status detected.
- Result: PASS

## T03 – Constraint Violation
- Expected: Negative duration should be rejected.
- Test Input: Synthetic record with duration_seconds = -10.
- Observed: Negative duration rejected by validation script.
- Result: PASS

## Assumptions
- All five fields are required.
- Duration must be a positive number.
- Empty status and negative duration are treated as invalid.
- Synthetic test records are used for negative testing.

## Limitations
Validation is automated using a Python script and GitHub Actions. Synthetic test records are used for negative testing. The script does not currently check duplicate run IDs or validate allowed stage and status values.
