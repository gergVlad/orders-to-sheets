from sheets import filter_new_orders


def test_skips_orders_already_in_sheet():
    orders = [{"order_id": "1001"}, {"order_id": "1002"}]

    assert filter_new_orders(orders, {"1001"}) == [{"order_id": "1002"}]


def test_skips_duplicates_inside_file():
    orders = [{"order_id": "1002"}, {"order_id": "1002"}]

    assert filter_new_orders(orders, set()) == [{"order_id": "1002"}]


def test_does_not_change_existing_ids():
    existing_ids = {"1001"}

    filter_new_orders([{"order_id": "1002"}], existing_ids)

    assert existing_ids == {"1001"}
