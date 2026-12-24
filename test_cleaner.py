from decimal import Decimal

import pytest

from cleaner import clean_date, clean_phone, clean_row, clean_total


def test_total_removes_dollar_and_commas():
    assert clean_total("$1,250.00") == Decimal("1250.00")


def test_total_rejects_negative():
    with pytest.raises(ValueError, match="total is negative"):
        clean_total("-5")


def test_total_rejects_nan():
    with pytest.raises(ValueError, match="total is invalid"):
        clean_total("NaN")


def test_date_is_normalized():
    assert clean_date(" 2026-1-5 ") == "2026-01-05"


def test_date_rejects_impossible_day():
    with pytest.raises(ValueError, match="date is invalid"):
        clean_date("2026-02-30")


def test_phone_is_formatted():
    assert clean_phone("(212) 555-0101") == "+12125550101"


def test_phone_rejects_short_number():
    with pytest.raises(ValueError, match="phone is invalid"):
        clean_phone("555-01")


def test_row_returns_cleaned_order():
    row = {
        "order_id": " 1001 ",
        "customer": "Customer A",
        "phone": "(212) 555-0101",
        "total": "$48.00",
        "created_at": "2026-12-01",
    }

    order, error = clean_row(row)

    assert error is None
    assert order == {
        "order_id": "1001",
        "customer": "Customer A",
        "phone": "+12125550101",
        "total": Decimal("48.00"),
        "created_at": "2026-12-01",
    }


def test_row_collects_all_errors():
    row = {
        "order_id": "1002",
        "customer": None,
        "phone": "555-01",
        "total": "abc",
        "created_at": "2026-02-30",
    }

    order, error = clean_row(row)

    assert order is None
    assert error == (
        "customer is empty; phone is invalid; total is invalid; date is invalid"
    )
