from don_cua_khach import insert_position, orders_of

ORDERS = [
    ("KH01", "GH10021"),
    ("KH03", "GH10047"),
    ("KH03", "GH10052"),
    ("KH03", "GH10088"),
    ("KH05", "GH10113"),
    ("KH07", "GH10160"),
    ("KH07", "GH10194"),
]


def test_insert_position():
    keys = [o[0] for o in ORDERS]
    assert insert_position([], "KH01") == 0
    assert insert_position(keys, "KH00") == 0
    assert insert_position(keys, "KH03") == 1
    assert insert_position(keys, "KH04") == 4
    assert insert_position(keys, "KH09") == len(keys)


def test_empty_and_out_of_range_customers():
    assert orders_of([], "KH01") == []
    assert orders_of(ORDERS, "KH00") == []
    assert orders_of(ORDERS, "KH04") == []
    assert orders_of(ORDERS, "KH09") == []


def test_single_and_middle_customer():
    assert orders_of(ORDERS, "KH01") == ["GH10021"]
    assert orders_of(ORDERS, "KH03") == ["GH10047", "GH10052", "GH10088"]


def test_last_customer_no_index_error():
    assert orders_of(ORDERS, "KH07") == ["GH10160", "GH10194"]
