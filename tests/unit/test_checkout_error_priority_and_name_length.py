import pytest

from app.checkout_validation import validate_checkout


@pytest.mark.parametrize(
    ("first_name", "last_name", "postal_code", "expected"),
    [
        pytest.param("", "", "70000", "FIRST_NAME_REQUIRED", id="UT-VAL-06"),
        pytest.param("An", "", "", "LAST_NAME_REQUIRED", id="UT-VAL-08"),
    ],
)
def test_reports_first_required_field_when_two_fields_are_empty(
    first_name, last_name, postal_code, expected
):
    assert validate_checkout(first_name, last_name, postal_code) == expected


@pytest.mark.parametrize(
    ("first_name", "last_name"),
    [
        pytest.param("An", "Ng", id="UT-VAL-07-last-name-length-2"),
        pytest.param("A", "Nguyen", id="UT-VAL-09-first-name-length-1"),
        pytest.param("An", "B", id="UT-VAL-10-last-name-length-1"),
    ],
)
def test_accepts_required_names_at_short_valid_lengths(first_name, last_name):
    assert validate_checkout(first_name, last_name, "70000") is None
