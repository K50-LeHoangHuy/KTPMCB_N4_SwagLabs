from decimal import Decimal

from app.checkout_total import calculate_total


def test_ut_tot_01_adds_tax_to_backpack_price():
    assert calculate_total(Decimal("29.99"), Decimal("2.40")) == Decimal("32.39")


def test_ut_tot_02_adds_tax_to_bike_light_price():
    assert calculate_total(Decimal("9.99"), Decimal("0.80")) == Decimal("10.79")


def test_ut_tot_03_adds_tax_to_fleece_jacket_price():
    assert calculate_total(Decimal("49.99"), Decimal("4.00")) == Decimal("53.99")


def test_ut_tot_04_adds_tax_to_bolt_t_shirt_price():
    assert calculate_total(Decimal("15.99"), Decimal("1.28")) == Decimal("17.27")


def test_ut_tot_05_adds_tax_to_two_product_subtotal():
    assert calculate_total(Decimal("39.98"), Decimal("3.20")) == Decimal("43.18")
