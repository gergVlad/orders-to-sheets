import argparse
import csv
import sys

from cleaner import clean_row
from sheets import append_orders, filter_new_orders, get_worksheet

FIELDNAMES = ["order_id", "customer", "phone", "total", "created_at"]


def read_orders(path: str) -> tuple[list[dict], list[dict]]:
    """Read CSV and return (valid orders, rows with errors)."""

    orders = []
    invalid_rows = []

    with open(path, newline="", encoding="utf-8-sig") as csvfile:
        for row in csv.DictReader(csvfile):
            order, error = clean_row(row)

            if error:
                invalid_rows.append({**row, "error": error})
            else:
                orders.append(order)

    return orders, invalid_rows


def write_errors(path: str, rows: list[dict]) -> None:
    """Write invalid rows with error reasons to CSV."""

    with open(path, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(
            csvfile, fieldnames=FIELDNAMES + ["error"], extrasaction="ignore"
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Clean orders from CSV and sync them to Google Sheets."
    )
    parser.add_argument("csv_path", help="path to the CSV file with orders")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="show the result without writing to Google Sheets",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    try:
        orders, invalid_rows = read_orders(args.csv_path)
    except FileNotFoundError:
        sys.exit(f"File not found: {args.csv_path}")
    print(f"Valid: {len(orders)}, errors: {len(invalid_rows)}")

    for row in invalid_rows:
        print(row["order_id"], "-", row["error"])

    write_errors("errors.csv", invalid_rows)

    if args.dry_run:
        print("Dry run: nothing was written to Google Sheets")
        return

    worksheet = get_worksheet()
    existing_ids = set(worksheet.col_values(1)[1:])

    new_orders = filter_new_orders(orders, existing_ids)
    if new_orders:
        append_orders(worksheet, new_orders)
    skipped = len(orders) - len(new_orders)

    print(f"Added: {len(new_orders)}, skipped: {skipped}, errors: {len(invalid_rows)}")


if __name__ == "__main__":
    main()
