from decimal import Decimal, InvalidOperation
import csv
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

INPUT_FILE = "practice-data.csv"
OUTPUT_FILE = "validated_output.csv"

def validate_row(row):
    errors = []
    try:
        qty = Decimal(row["quantity"].strip())
    except (InvalidOperation, AttributeError):
        return None, ["quantity is not a valid number"]
    try:
        price = Decimal(row["unit_price"].strip())
    except (InvalidOperation, AttributeError):
        return None, ["unit_price is not a valid number"]

    if qty <= 0:
        errors.append(f"quantity must be > 0, got {qty}")
    if price < 0:
        errors.append(f"unit_price must be >= 0, got {price}")

    if errors:
        return None, errors

    total = (qty * price).quantize(Decimal("0.01"))
    return total, []

def main():
    valid_rows = []
    invalid_count = 0
    with open(INPUT_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total, errors = validate_row(row)
            if errors:
                logging.warning(f"{row['invoice_id']} REJECTED: {'; '.join(errors)}")
                invalid_count += 1
            else:
                row["line_total"] = str(total)
                row["status"] = "VALID"
                valid_rows.append(row)
                logging.info(f"{row['invoice_id']} VALID: total = {total}")

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["invoice_id","item","quantity","unit_price","line_total","status"])
        writer.writeheader()
        writer.writerows(valid_rows)

    print(f"Valid: {len(valid_rows)}, Invalid: {invalid_count}")
    print(f"Output written to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()