# Validation Evidence

## How to reproduce
Run: python validate.py
Input: practice-data.csv
Output: validated_output.csv + logs

| Case | Input | Expected | Observed | Evidence |
|---|---|---|---|---|
| 1. Valid positive qty | INV-001, qty=2, price=450.50 | VALID, total=901.00 | VALID, total=901.00 | validated_output.csv contains INV-001 with 901.00 |
| 2. Zero quantity | INV-003, qty=0 | REJECTED, quantity must be > 0 | REJECTED, quantity must be > 0 | Log: INV-003 REJECTED |
| 3. Negative quantity | INV-004, qty=-1 | REJECTED, quantity must be > 0 | REJECTED, quantity must be > 0 | Log: INV-004 REJECTED |
| 4. Decimal precision | INV-002, qty=5, price=19.99 | VALID, total=99.95 | VALID, total=99.95 | validated_output.csv contains 99.95, no float error |

## Summary
Valid: 4 (INV-001, INV-002, INV-005, INV-006)
Invalid: 2 (INV-003, INV-004)