import csv

from cleaner import clean_row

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


if __name__ == "__main__":
    orders, invalid_rows = read_orders("sample_orders.csv")
    print(f"Valid: {len(orders)}, errors: {len(invalid_rows)}")

    for row in invalid_rows:
        print(row["order_id"], "-", row["error"])

    write_errors("errors.csv", invalid_rows)
