from playwright.sync_api import expect

from .pages import CartPage, start_checkout

BACKPACK = "Sauce Labs Backpack"


def test_tc_chk_085_missing_first_name_shows_error(page, products):
    checkout = start_checkout(page, products, BACKPACK)
    checkout.fill_information("", "Nguyen", "70000")
    checkout.continue_to_overview()
    checkout.expect_title("Checkout: Your Information")
    expect(checkout.error).to_be_visible()
    expect(checkout.error).to_contain_text("First Name is required")


def test_tc_chk_098_finish_shows_confirmation_and_clears_cart(page, products):
    checkout = start_checkout(page, products, BACKPACK)
    checkout.fill_information("An", "Nguyen", "70000")
    checkout.continue_to_overview()
    checkout.expect_title("Checkout: Overview")
    checkout.finish()
    checkout.expect_complete()
    checkout.open_cart()
    cart = CartPage(page)
    cart.expect_open()
    expect(cart.items).to_have_count(0)
