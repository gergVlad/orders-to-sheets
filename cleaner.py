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


FIELD_CLEANERS = {
    "phone": clean_phone,
    "total": clean_total,
    "created_at": clean_date,
}


def clean_row(row: dict) -> tuple[dict | None, str | None]:
    """Return (order, None) or (None, reasons) for a CSV row."""

    errors = []
    order = {}

    for field in ("order_id", "customer"):
        order[field] = (row.get(field) or "").strip()
        if order[field] == "":
            errors.append(f"{field} is empty")

    for field, cleaner in FIELD_CLEANERS.items():
        try:
            order[field] = cleaner(row.get(field))
        except ValueError as e:
            errors.append(str(e))

    if errors:
        return None, "; ".join(errors)

    return order, None
