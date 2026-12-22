from .pages import start_checkout

BACKPACK = "Sauce Labs Backpack"
BIKE_LIGHT = "Sauce Labs Bike Light"


def test_tc_chk_095_item_total_matches_reference(page, products, product_prices):
    checkout = start_checkout(page, products, BACKPACK, BIKE_LIGHT)
    checkout.fill_information("An", "Nguyen", "70000")
    checkout.continue_to_overview()
    checkout.expect_title("Checkout: Overview")
    checkout.expect_item_total(product_prices[BACKPACK] + product_prices[BIKE_LIGHT])
