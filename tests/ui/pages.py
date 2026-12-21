from decimal import Decimal
import re

from playwright.sync_api import Page, expect

BASE_URL = "https://www.saucedemo.com/"


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.login_button = page.get_by_role("button", name="Login", exact=True)

    def open(self):
        self.page.goto(BASE_URL)

    def sign_in(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def expect_open(self):
        expect(self.login_button).to_be_visible()
        expect(self.username).to_be_visible()
        expect(self.password).to_be_visible()


class ShopPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.locator(".title")
        self.cart_badge = page.locator(".shopping_cart_badge")

    def expect_title(self, title: str):
        expect(self.title).to_have_text(title)

    def open_cart(self):
        self.page.locator(".shopping_cart_link").click()


class ProductsPage(ShopPage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cards = page.locator(".inventory_item")
        self.names = self.cards.locator(".inventory_item_name")
        self.prices = self.cards.locator(".inventory_item_price")
        self.sort_box = page.locator(".product_sort_container")

    def expect_open(self):
        expect(self.page).to_have_url(BASE_URL + "inventory.html")
        self.expect_title("Products")

    def product_button(self, product: str, button_name: str):
        card = self.cards.filter(has=self.page.get_by_text(product, exact=True))
        return card.get_by_role("button", name=button_name, exact=True)

    def add_product(self, product: str):
        self.product_button(product, "Add to cart").click()

    def remove_product(self, product: str):
        self.product_button(product, "Remove").click()

    def open_details(self, product: str):
        card = self.cards.filter(has=self.page.get_by_text(product, exact=True))
        card.locator(".inventory_item_name").click()

    def sort_by(self, label: str):
        self.sort_box.select_option(label=label)

    def log_out(self):
        self.page.get_by_role("button", name="Open Menu", exact=True).click()
        self.page.locator('#logout_sidebar_link, [data-test="logout-sidebar-link"]').click()


class ProductDetailsPage(ShopPage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.product_name = page.locator(".inventory_details_name")
        self.back_button = page.get_by_role("button", name="Back to products", exact=True)

    def back_to_products(self):
        self.back_button.click()


class CartPage(ShopPage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.items = page.locator(".cart_item")
        self.names = self.items.locator(".inventory_item_name")
        self.prices = self.items.locator(".inventory_item_price")

    def expect_open(self):
        self.expect_title("Your Cart")

    def checkout(self):
        self.page.get_by_role("button", name="Checkout", exact=True).click()

    def continue_shopping(self):
        self.page.get_by_role("button", name="Continue Shopping", exact=True).click()


class CheckoutPage(ShopPage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.error = page.get_by_test_id("error")
        self.item_total = page.locator(".summary_subtotal_label")
        self.confirmation = page.locator(".complete-header")

    def fill_information(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)

    def continue_to_overview(self):
        self.page.get_by_role("button", name="Continue", exact=True).click()

    def finish(self):
        self.page.get_by_role("button", name="Finish", exact=True).click()

    def expect_item_total(self, total: Decimal):
        expect(self.item_total).to_have_text(f"Item total: ${total:.2f}")

    def expect_complete(self):
        self.expect_title("Checkout: Complete!")
        expect(self.confirmation).to_have_text(re.compile(r"thank you for your order", re.I))


def start_checkout(page, products, *items):
    for item in items:
        products.add_product(item)
    products.open_cart()
    cart = CartPage(page)
    cart.expect_open()
    cart.checkout()
    checkout = CheckoutPage(page)
    checkout.expect_title("Checkout: Your Information")
    return checkout
