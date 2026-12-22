from playwright.sync_api import expect


def test_tc_sort_045_prices_ascending(products, product_prices):
    products.sort_by("Name (A to Z)")
    products.sort_by("Price (low to high)")
    expected = [f"${price:.2f}" for price in sorted(product_prices.values())]
    expect(products.prices).to_have_text(expected)


def test_tc_sort_047_prices_descending(products, product_prices):
    products.sort_by("Name (Z to A)")
    products.sort_by("Price (high to low)")
    expected = [f"${price:.2f}" for price in sorted(product_prices.values(), reverse=True)]
    expect(products.prices).to_have_text(expected)
