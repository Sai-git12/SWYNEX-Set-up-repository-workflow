# Task 1 – Branch Workflow Diagram

## 1. Git Branch Workflow

```text
       feature/task-work
               |
               | Pull Request #1
               v
            develop
               |
               | Pull Request #2
               v
             main
               |
       Approval Required
               |
       Protected Release
```

## 2. Workflow Description

1. `feature/task-work` – Task files and changes are created.
2. `develop` – Changes are reviewed and merged through Pull Request #1.
3. `main` – Validated changes are proposed through Pull Request #2.
4. `main` is protected and requires at least one approving review before merging.

## 3. Original-to-Output Data Workflow

```text
       practice-data.csv
               |
               v
     Python Validation Script
      (docs/validate_data.py)
               |
               v
         GitHub Actions
               |
               v
       Validation Results
          (T01, T02, T03)
               |
               v
            PASS / FAIL
```

## 4. Data Workflow Description

1. `practice-data.csv` – Original synthetic practice input containing 24 records.
2. `docs/validate_data.py` – Python script validates required fields and positive duration.
3. GitHub Actions – Automatically executes the validation script.
4. `docs/validation-results.md` – Contains the expected results, observed results, and test outcomes.
5. Each validation test reports PASS or FAIL.

## 5. Evidence

- PR #1: Feature branch merged into develop.
- PR #2: Approval required before merging into main.
- Main branch protection prevents unauthorized release.
- GitHub Actions successfully executed all three validation tests.
- T01 – Normal Input: PASS.
- T02 – Empty Status: PASS.
- T03 – Negative Duration: PASS.

## 6. Current Status

PR #2 is open and awaiting an approving review. No bypass was used.

The branch protection and validation workflow have been configured successfully.
