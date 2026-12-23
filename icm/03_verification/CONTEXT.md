# 03 Verify and record release evidence

## Inputs
[Changes](../02_implementation/CHANGES.md), [acceptance criteria](../01_review/REVIEW.md), [helper checks](../../tests/test_workflows.py) and the revision under review.

## Process
First inspect the actual diff and compile changed Python without executing it. Run tests only on explicit request or during final verification immediately before an approved merge. Run each authorized suite once. Use isolated fictional profiles. Separate host behavior from helper output.

## Outputs
Write [check.md](check.md) with scope, outcome, revision, remaining gaps and next action. Use pass or fail for checks actually performed. A pending check must never be treated as release approval.

## Check
Confirm the record distinguishes source review, compilation, automated tests, host conversations and clinical evaluation. Before release, resolve failures and recheck any evidence affected by newer edits.
