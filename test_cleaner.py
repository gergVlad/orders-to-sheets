from decimal import Decimal

import pytest

from cleaner import clean_total


def test_total_removes_dollar_and_commas():
    assert clean_total("$1,250.00") == Decimal("1250.00")


def test_total_rejects_negative():
    with pytest.raises(ValueError, match="total is negative"):
        clean_total("-5")
