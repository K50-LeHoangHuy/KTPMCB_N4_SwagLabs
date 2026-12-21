def validate_checkout(
    first_name: str,
    last_name: str,
    postal_code: str,
) -> str | None:
    """Trả về mã lỗi của trường trống đầu tiên, hoặc None nếu đã điền đủ."""
    if first_name == "":
        return "FIRST_NAME_REQUIRED"

    if last_name == "":
        return "LAST_NAME_REQUIRED"

    if postal_code == "":
        return "POSTAL_CODE_REQUIRED"

    return None
