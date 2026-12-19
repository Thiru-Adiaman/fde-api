import pytest
from plates import is_valid
from twttr import shorten
from camel import convert

@pytest.mark.parametrize("plate", ["ABCDEF", "CS", "CS50", "AAA222"])
def test_valid(plate):
    assert is_valid(plate)

@pytest.mark.parametrize("plate", ["", "H", "CS05", "AAA22A", "AA1A2", "PI3.14", "OUTATIME", "50CS"])
def test_invalid(plate):
    assert not is_valid(plate)
    
@pytest.mark.parametrize("text, expected", [
    ("AEIOUT", "T"),
    ("asa", "s"),
    ("sssee", "sss"),
    ("stynmk", "stynmk"),
])
def test_shorten(text, expected):
    assert shorten(text) == expected
    
@pytest.mark.parametrize("text, expected", [
    ("name", "name"),
    ("firstName", "first_name"),
    ("preferredFirstName", "preferred_first_name"),
    
])
def test_convert(text, expected):
    assert convert(text) == expected