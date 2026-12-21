from decimal import Decimal

from app.cart_subtotal import calculate_subtotal


def test_ut_sub_06_counts_both_products_with_same_price():
    prices = [Decimal("15.99"), Decimal("15.99")]
    assert calculate_subtotal(prices) == Decimal("31.98")


def test_ut_sub_07_totals_fleece_jacket_and_onesie():
    prices = [Decimal("49.99"), Decimal("7.99")]
    assert calculate_subtotal(prices) == Decimal("57.98")


def test_ut_sub_08_totals_backpack_bike_light_and_onesie():
    prices = [Decimal("29.99"), Decimal("9.99"), Decimal("7.99")]
    assert calculate_subtotal(prices) == Decimal("47.97")


def test_ut_sub_09_totals_backpack_fleece_jacket_and_bolt_t_shirt():
    prices = [Decimal("29.99"), Decimal("49.99"), Decimal("15.99")]
    assert calculate_subtotal(prices) == Decimal("95.97")


def test_ut_sub_10_totals_all_six_products():
    prices = [
        Decimal("29.99"),
        Decimal("9.99"),
        Decimal("15.99"),
        Decimal("49.99"),
        Decimal("7.99"),
        Decimal("15.99"),
    ]
    assert calculate_subtotal(prices) == Decimal("129.94")
