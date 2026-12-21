from playwright.sync_api import expect

from .pages import ProductDetailsPage

BACKPACK = "Sauce Labs Backpack"


def test_tc_inv_021_shows_six_reference_products(products, product_prices):
    expect(products.cards).to_have_count(len(product_prices))
    assert sorted(products.names.all_text_contents()) == sorted(product_prices)


def test_tc_det_035_back_to_products_from_backpack(page, products):
    products.open_details(BACKPACK)
    details = ProductDetailsPage(page)
    expect(details.product_name).to_have_text(BACKPACK)
    details.back_to_products()
    products.expect_open()
