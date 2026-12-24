import csv

from cleaner import clean_row


def read_orders(path: str) -> tuple[list[dict], list[dict]]:
    """Read CSV and return (valid orders, rows with errors)."""

    orders = []
    invalid_rows = []

    with open(path, newline="", encoding="utf-8") as csvfile:
        for row in csv.DictReader(csvfile):
            order, error = clean_row(row)

            if error:
                invalid_rows.append({**row, "error": error})
            else:
                orders.append(order)

    return orders, invalid_rows


if __name__ == "__main__":
    orders, invalid_rows = read_orders("sample_orders.csv")
    print(f"Valid: {len(orders)}, errors: {len(invalid_rows)}")

    for row in invalid_rows:
        print(row["order_id"], "-", row["error"])
