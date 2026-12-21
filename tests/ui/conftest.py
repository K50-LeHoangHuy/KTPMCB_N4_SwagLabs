import csv
from decimal import Decimal
from pathlib import Path
import os

import pytest

from .pages import LoginPage, ProductsPage


@pytest.fixture(scope="session", autouse=True)
def configure_test_ids(playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture(scope="session")
def credentials():
    password = os.getenv("SWAG_PASSWORD")
    if not password:
        pytest.fail("Hãy thiết lập biến môi trường SWAG_PASSWORD trước khi chạy UI.", pytrace=False)
    return os.getenv("SWAG_USERNAME", "standard_user"), password


@pytest.fixture(scope="session")
def product_prices():
    data_file = Path(__file__).resolve().parents[1] / "data" / "products.csv"
    with data_file.open(encoding="utf-8-sig", newline="") as source:
        prices = {
            row["product_name"]: Decimal(row["price_usd"])
            for row in csv.DictReader(source)
        }
    assert len(prices) == 6, "Bảng tham chiếu cần đủ 6 sản phẩm."
    return prices


@pytest.fixture
def products(page, credentials):
    login = LoginPage(page)
    login.open()
    login.sign_in(*credentials)
    screen = ProductsPage(page)
    screen.expect_open()
    return screen
