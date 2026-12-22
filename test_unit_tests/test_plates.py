import pytest
from plates import is_valid

#“All vanity plates must start with at least two letters.”
def test_starts_with_2_letters():
    assert is_valid("CS50") == True
    assert is_valid("50CS") == False

#“… vanity plates may contain a maximum of 6 characters (letters or numbers) and a minimum of 2 characters.”
def test_char_count_in_vanity_plates():
    assert is_valid("C") == False
    assert is_valid("CS500000") == False
    assert is_valid("CS50") == True

#“Numbers cannot be used in the middle of a plate; they must come at the end. For example, AAA222 would be an acceptable … vanity plate; AAA22A would not be acceptable. The first number used cannot be a ‘0’.”
def test_numbers_only_in_middle():
    assert is_valid("AAA222") == True
    assert is_valid("AAA22A") == False

#“No periods, spaces, or punctuation marks are allowed.”
def test_no_special_character():
    assert is_valid("PI3.14") == False
    assert is_valid("PI 314") == False    