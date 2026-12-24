import os

import gspread
from dotenv import load_dotenv


def get_worksheet() -> gspread.Worksheet:
    """Open the first worksheet of the configured spreadsheet."""

    load_dotenv()
    client = gspread.service_account(filename=os.environ["GOOGLE_CREDENTIALS"])
    return client.open_by_key(os.environ["SPREADSHEET_ID"]).sheet1


def filter_new_orders(orders: list[dict], existing_ids: set[str]) -> list[dict]:
    """Return orders that are not in the sheet yet, without duplicates."""

    result = []
    seen = set(existing_ids)
    for order in orders:
        if order["order_id"] in seen:
            continue
        result.append(order)
        seen.add(order["order_id"])
    return result


def append_orders(worksheet: gspread.Worksheet, orders: list[dict]) -> None:
    """Append orders to the worksheet in one request."""

    rows = [
        [
            order["order_id"],
            order["customer"],
            order["phone"],
            float(order["total"]),
            order["created_at"],
        ]
        for order in orders
    ]
    worksheet.append_rows(rows, value_input_option="RAW")
