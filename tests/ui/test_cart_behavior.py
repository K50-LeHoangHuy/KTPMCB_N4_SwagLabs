from playwright.sync_api import expect

from .pages import CartPage

BACKPACK = "Sauce Labs Backpack"


def test_tc_cart_061_adding_backpack_shows_one_line(page, products):
    products.add_product(BACKPACK)
    products.open_cart()
    cart = CartPage(page)
    cart.expect_open()
    expect(cart.names).to_have_text([BACKPACK])


def test_tc_cart_066_removing_last_product_empties_cart(page, products):
    products.add_product(BACKPACK)
    expect(products.cart_badge).to_have_text("1")
    products.remove_product(BACKPACK)
    expect(products.product_button(BACKPACK, "Add to cart")).to_be_visible()
    expect(products.cart_badge).to_have_count(0)
    products.open_cart()
    cart = CartPage(page)
    cart.expect_open()
    expect(cart.items).to_have_count(0)
