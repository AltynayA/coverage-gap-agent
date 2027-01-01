from demo.discount import calculate_discount


def test_regular_user():
    assert calculate_discount(1, [100.0]) == 5.0
