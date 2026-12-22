# SWYNEX – Set up Repository Workflow

## Project Overview
This project demonstrates a simulated DevOps delivery pipeline with a GitHub branch workflow, protected release path, and automated data validation.

## 1. Branch Workflow
The repository uses three branches:

- `feature/task-work` – Development of task changes.
- `develop` – Integration and validation.
- `main` – Protected release branch.

Workflow:

`feature/task-work` → Pull Request → `develop` → Pull Request → `main`

The main branch requires at least one approving review before merging.

## 2. Input Files

- `practice-data.csv` – Supplied synthetic practice dataset containing 24 records.
- `mock-input.json` – Additional synthetic input.
- `data-dictionary.csv` – Field descriptions.
- `validation-template.csv` – Validation test template.

## 3. Validation

Python validation script: `docs/validate_data.py`

The script checks:
- Required fields are populated.
- Duration values are positive numbers.
- Empty status is rejected.
- Negative duration is rejected.

Three validation cases were executed successfully through GitHub Actions.

## 4. Validation Results

| Test | Description | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty status | PASS |
| T03 | Negative duration | PASS |

Detailed results are available in `docs/validation-results.md`.

## 5. Automated Workflow

GitHub Actions workflow:

`.github/workflows/validation.yml`

It runs the Python validation script when changes are pushed to or submitted through a pull request targeting `develop`.

## 6. Original-to-Output Workflow

`practice-data.csv` → Python validation script → GitHub Actions → Validation results.

## 7. Setup Instructions

Requirements:
- Git
- Python 3.12
- GitHub account

To run validation locally from the repository root:

`python docs/validate_data.py`

To view automated execution, open the GitHub Actions tab and select Data Validation.

## 8. Assumptions

- All five CSV fields are required.
- Duration must be a positive integer.
- Synthetic test records are used for negative testing.

## 9. Limitations

- Duplicate run IDs are not currently checked.
- Allowed stage and status values are not validated against a defined list.
- This is a simulated practice project, not a production deployment.
- No real client data, credentials, or production systems are used.
