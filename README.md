# Task 2 - Automate Validation

Validate positive quantities and compute invoice totals using Decimal arithmetic.

## Input
practice-data.csv - synthetic practice data. Columns: invoice_id, item, quantity, unit_price

## How to run
python validate.py

## Output
validated_output.csv - only VALID rows with line_total and status
Logs show VALID / REJECTED for each row.

## Rules
- quantity must be > 0
- unit_price must be >= 0
- total = quantity * unit_price using Decimal, quantized to 2 decimals

## Assumptions / Limitations
- Synthetic data only, no real client data
- No credentials or personal info
- Runs locally, Python 3

## Workflow
practice-data.csv -> validate.py -> validated_output.csv + logs

## Evidence
See validation_evidence.md for 4 validation cases with Expected vs Observed.