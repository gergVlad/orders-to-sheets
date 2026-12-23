from decimal import Decimal, InvalidOperation

def clean_total(value: str) -> Decimal:
    """Convert order total to Decimal or raise ValueError."""

    if value is None:
        raise ValueError('total is empty')

    value = value.replace(',', '').replace('$', '').strip()

    if value == '':
        raise ValueError('total is empty')

    try:
        result = Decimal(value)
    except InvalidOperation:
        raise ValueError('total is invalid') from None

    if not result.is_finite():
        raise ValueError('total is invalid')

    if result < 0:
        raise ValueError('total is negative')

    return result