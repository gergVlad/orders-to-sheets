from decimal import Decimal, InvalidOperation
from datetime import datetime

DATE_FORMAT = "%Y-%m-%d"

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
