from decimal import Decimal


def calculate_total(item_total: Decimal, tax: Decimal) -> Decimal:
    """Tính Total từ Item total và Tax đã xác định."""
    return item_total + tax
