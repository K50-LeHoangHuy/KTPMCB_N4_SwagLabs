from collections.abc import Iterable
from decimal import Decimal


def calculate_subtotal(prices: Iterable[Decimal]) -> Decimal:
    """Tính Item total bằng cách cộng giá của từng sản phẩm."""
    subtotal = Decimal("0.00")
    for price in prices:
        subtotal += price
    return subtotal
