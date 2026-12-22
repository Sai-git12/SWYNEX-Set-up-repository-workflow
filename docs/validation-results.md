# Task 1 – Validation Results

## Input File
practice-data.csv

Total records: 24

## T01 – Normal Input
- Expected: All required fields should contain valid values.
- Observed: Based on the 24 records provided, all required fields are populated, run IDs are unique, and durations are positive numbers.
- Result: PASS

## T02 – Missing or Empty Input
- Expected: Empty required fields should be detected.
- Test Input: Synthetic record with empty status.
- Observed: Empty status detected.
- Result: PASS

## T03 – Constraint Violation
- Expected: Negative duration should be rejected.
- Test Input: Synthetic record with duration_seconds = -10.
- Observed: Not executed yet.
- Result: NOT RUN

## Assumptions
- All five fields are required.
- Duration must be a positive number.
- Empty status and negative duration are treated as invalid.
- Synthetic test records are used for negative testing.

## Limitations
These are manual validation checks. No automated validation script has been implemented.
