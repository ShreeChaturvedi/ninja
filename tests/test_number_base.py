import pytest
from number import Base


def test_base_hex_string_to_decimal_digits():
    # 0xFF -> base 10
    assert Base("FF", 10, 16) == "255"


def test_base_int_zero():
    assert Base(0, 16) == "0"
    assert Base("0", 2, 10) == "0"


def test_base_decimal_to_hex():
    assert Base(255, 16) == "FF"


def test_base_rejects_invalid_digit():
    with pytest.raises(ValueError, match="invalid digit"):
        Base("G", 10, 16)


def test_base_rejects_bad_type():
    with pytest.raises(TypeError):
        Base(3.14, 10)  # type: ignore[arg-type]
