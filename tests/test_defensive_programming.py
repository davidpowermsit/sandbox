import pytest

from sandbox.scrapbook.python_basics.defensive_programming import number_from_list_of_digits

# ---- automated unit tests ----


def test_typical_list_returns_number() -> None:
    expected = 140
    given = [1, 4, 0]
    actual = number_from_list_of_digits(given)
    assert expected == actual


def test_list_with_zero_in_the_middle_keeps_the_zero() -> None:
    expected = 105
    given = [1, 0, 5]
    actual = number_from_list_of_digits(given)
    assert expected == actual


def test_leading_zero_is_dropped() -> None:
    expected = 1
    given = [0, 1]
    actual = number_from_list_of_digits(given)
    assert expected == actual


def test_negative_digit_raises_value_error() -> None:
    given = [1, -2]
    with pytest.raises(ValueError):
        number_from_list_of_digits(given)


def test_digit_above_9_raises_value_error() -> None:
    given = [1, 10]
    with pytest.raises(ValueError):
        number_from_list_of_digits(given)


def test_empty_list_raises_value_error() -> None:
    given: list[int] = []
    with pytest.raises(ValueError):
        number_from_list_of_digits(given)


def test_float_digit_raises_type_error() -> None:
    given = [1.5, 2]
    with pytest.raises(TypeError):
        number_from_list_of_digits(given)  # type: ignore[arg-type]


def test_string_digit_raises_type_error() -> None:
    given = [1, "2"]
    with pytest.raises(TypeError):
        number_from_list_of_digits(given)  # type: ignore[arg-type]


def test_none_digit_raises_type_error() -> None:
    given = [1, None]
    with pytest.raises(TypeError):
        number_from_list_of_digits(given)  # type: ignore[arg-type]


def test_bool_digit_raises_type_error() -> None:
    given = [True, 0]
    with pytest.raises(TypeError):
        number_from_list_of_digits(given)


def test_string_instead_of_list_raises_type_error() -> None:
    given = "140"
    with pytest.raises(TypeError):
        number_from_list_of_digits(given)  # type: ignore[arg-type]


def test_none_instead_of_list_raises_type_error() -> None:
    given = None
    with pytest.raises(TypeError):
        number_from_list_of_digits(given)  # type: ignore[arg-type]
