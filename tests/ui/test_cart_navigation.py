from playwright.sync_api import expect

from .pages import CartPage

BACKPACK = "Sauce Labs Backpack"


def test_tc_cart_069_continue_shopping_keeps_backpack(page, products, product_prices):
    products.add_product(BACKPACK)
    products.open_cart()
    cart = CartPage(page)
    cart.expect_open()
    cart.continue_shopping()
    products.expect_open()
    products.open_cart()
    cart.expect_open()
    expect(cart.names).to_have_text([BACKPACK])
    expect(cart.prices).to_have_text([f"${product_prices[BACKPACK]:.2f}"])
