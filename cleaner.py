from datetime import datetime
from decimal import Decimal, InvalidOperation

import phonenumbers

DATE_FORMAT = "%Y-%m-%d"
DEFAULT_REGION = "US"


def clean_total(value: str) -> Decimal:
    """Convert order total to Decimal or raise ValueError."""

    if value is None:
        raise ValueError("total is empty")

    value = value.replace(",", "").replace("$", "").strip()

    if value == "":
        raise ValueError("total is empty")

    try:
        result = Decimal(value)
    except InvalidOperation:
        raise ValueError("total is invalid") from None

    if not result.is_finite():
        raise ValueError("total is invalid")

    if result < 0:
        raise ValueError("total is negative")

    return result


def clean_date(value: str) -> str:
    """Convert order date to YYYY-MM-DD or raise ValueError."""

    if value is None:
        raise ValueError("date is empty")

    value = value.strip()

    if value == "":
        raise ValueError("date is empty")

    try:
        result = datetime.strptime(value, DATE_FORMAT)
    except ValueError:
        raise ValueError("date is invalid") from None

    return result.strftime(DATE_FORMAT)


def clean_phone(value: str) -> str:
    """Convert phone to E.164 format or raise ValueError."""

    if value is None:
        raise ValueError("phone is empty")

    value = value.strip()

    if value == "":
        raise ValueError("phone is empty")

    try:
        result = phonenumbers.parse(value, DEFAULT_REGION)
    except phonenumbers.NumberParseException:
        raise ValueError("phone is invalid") from None

    if not phonenumbers.is_valid_number(result):
        raise ValueError("phone is invalid")

    return phonenumbers.format_number(result, phonenumbers.PhoneNumberFormat.E164)


def clean_row(row: dict) -> tuple[dict | None, str | None]:
    """Return (order, None) or (None, reasons) for a CSV row."""

    errors = []
    order = {}

    order["order_id"] = (row.get("order_id") or "").strip()
    if order["order_id"] == "":
        errors.append("order_id is empty")

    order["customer"] = (row.get("customer") or "").strip()
    if order["customer"] == "":
        errors.append("customer is empty")

    try:
        order["phone"] = clean_phone(row.get("phone"))
    except ValueError as e:
        errors.append(str(e))

    try:
        order["total"] = clean_total(row.get("total"))
    except ValueError as e:
        errors.append(str(e))

    try:
        order["created_at"] = clean_date(row.get("created_at"))
    except ValueError as e:
        errors.append(str(e))

    if errors:
        return None, "; ".join(errors)

    return order, None
