from decimal import Decimal

from app.cart_subtotal import calculate_subtotal


def test_ut_sub_01_totals_backpack():
    assert calculate_subtotal([Decimal("29.99")]) == Decimal("29.99")


def test_ut_sub_02_totals_bike_light():
    assert calculate_subtotal([Decimal("9.99")]) == Decimal("9.99")


def test_ut_sub_03_totals_empty_price_list():
    assert calculate_subtotal([]) == Decimal("0.00")


def test_ut_sub_04_totals_backpack_and_bike_light():
    prices = [Decimal("29.99"), Decimal("9.99")]
    assert calculate_subtotal(prices) == Decimal("39.98")


def test_ut_sub_05_totals_bike_light_and_onesie():
    prices = [Decimal("9.99"), Decimal("7.99")]
    assert calculate_subtotal(prices) == Decimal("17.98")
