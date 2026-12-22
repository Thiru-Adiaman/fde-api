import pytest
from fuel import convert, gauge


# convert: valid fractions
def test_convert_simple_fraction():
    assert convert("1/4") == 25


def test_convert_half():
    assert convert("1/2") == 50


def test_convert_zero_numerator():
    assert convert("0/5") == 0


def test_convert_full_tank():
    assert convert("4/4") == 100


def test_convert_rounds_up():
    assert convert("2/3") == 67


def test_convert_rounds_down():
    assert convert("1/3") == 33


def test_convert_numerator_larger_digits():
    assert convert("99/100") == 99


# convert: ZeroDivisionError
def test_convert_zero_denominator():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")


def test_convert_zero_over_zero():
    with pytest.raises(ZeroDivisionError):
        convert("0/0")


# convert: ValueError
def test_convert_numerator_greater_than_denominator():
    with pytest.raises(ValueError):
        convert("3/2")


def test_convert_letters():
    with pytest.raises(ValueError):
        convert("cat/dog")


def test_convert_one_letter_part():
    with pytest.raises(ValueError):
        convert("3/dog")
    with pytest.raises(ValueError):
        convert("cat/4")


def test_convert_float_parts():
    with pytest.raises(ValueError):
        convert("1.5/3")
    with pytest.raises(ValueError):
        convert("1/3.5")


def test_convert_no_slash():
    with pytest.raises(ValueError):
        convert("3")


def test_convert_too_many_parts():
    with pytest.raises(ValueError):
        convert("1/2/3")


def test_convert_empty_string():
    with pytest.raises(ValueError):
        convert("")


def test_convert_missing_parts():
    with pytest.raises(ValueError):
        convert("/")
    with pytest.raises(ValueError):
        convert("1/")
    with pytest.raises(ValueError):
        convert("/4")


def test_convert_negative_numbers():
    with pytest.raises(ValueError):
        convert("-1/4")
    with pytest.raises(ValueError):
        convert("1/-4")


# gauge
def test_gauge_empty():
    assert gauge(0) == "E"


def test_gauge_one_percent_is_empty():
    assert gauge(1) == "E"


def test_gauge_two_percent():
    assert gauge(2) == "2%"


def test_gauge_middle():
    assert gauge(50) == "50%"


def test_gauge_98_percent():
    assert gauge(98) == "98%"


def test_gauge_99_percent_is_full():
    assert gauge(99) == "F"


def test_gauge_full():
    assert gauge(100) == "F"