from decimal import Decimal

import pytest

from cleaner import clean_date, clean_phone, clean_total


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
