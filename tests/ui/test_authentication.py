from playwright.sync_api import expect

from .pages import BASE_URL, LoginPage, ProductsPage


def test_tc_log_001_valid_login_opens_products(page, credentials):
    login = LoginPage(page)
    login.open()
    login.sign_in(*credentials)
    ProductsPage(page).expect_open()


def test_tc_log_019_products_requires_login_after_logout(page, products):
    products.log_out()
    login = LoginPage(page)
    login.expect_open()
    page.goto(BASE_URL + "inventory.html")
    login.expect_open()
    expect(products.cards).to_have_count(0)
