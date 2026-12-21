from app.checkout_validation import validate_checkout


def test_ut_val_01_accepts_all_required_fields():
    result = validate_checkout("An", "Nguyen", "70000")

    assert result is None


def test_ut_val_02_reports_missing_first_name():
    result = validate_checkout("", "Nguyen", "70000")

    assert result == "FIRST_NAME_REQUIRED"


def test_ut_val_03_reports_missing_last_name():
    result = validate_checkout("An", "", "70000")

    assert result == "LAST_NAME_REQUIRED"


def test_ut_val_04_reports_missing_postal_code():
    result = validate_checkout("An", "Nguyen", "")

    assert result == "POSTAL_CODE_REQUIRED"


def test_ut_val_05_reports_first_name_first_when_all_fields_are_empty():
    result = validate_checkout("", "", "")

    assert result == "FIRST_NAME_REQUIRED"
