# Task 1 – Branch Workflow Diagram

## Git Branch Workflow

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

## Workflow Description

1. `feature/task-work` – Task files and changes are created.
2. `develop` – Changes are reviewed and merged through Pull Request #1.
3. `main` – Validated changes are proposed through Pull Request #2.
4. `main` is protected and requires at least one approving review before merging.

## Evidence

- PR #1: Feature branch merged into develop.
- PR #2: Approval required before merging into main.
- Main branch protection prevents unauthorized release.

## Current Status

PR #2 is open and awaiting an approving review. No bypass was used.
