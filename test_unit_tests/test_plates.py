import pytest
from plates import is_valid


# rule 1: must start with at least two letters
def test_starts_with_two_letters():
    assert is_valid("CS50")


def test_starts_with_numbers():
    assert not is_valid("50CS")


def test_first_character_is_a_number():
    assert not is_valid("1ABC")


def test_second_character_is_a_number():
    assert not is_valid("A1")
    assert not is_valid("A123")


def test_only_numbers():
    assert not is_valid("1234")


# rule 2: between 2 and 6 characters
def test_empty_string():
    assert not is_valid("")


def test_single_character():
    assert not is_valid("C")


def test_minimum_length_two_letters():
    assert is_valid("AA")


def test_two_letters_only():
    assert is_valid("CS")


def test_maximum_length_six_characters():
    assert is_valid("ABC123")
    assert is_valid("ABCDEF")


def test_seven_characters_is_too_long():
    assert not is_valid("ABCD123")
    assert not is_valid("ABCDEFG")


def test_very_long_plate():
    assert not is_valid("CS500000")


# rule 3: numbers only at the end
def test_numbers_at_the_end():
    assert is_valid("AAA222")
    assert is_valid("AA1")


def test_letter_after_numbers():
    assert not is_valid("AAA22A")
    assert not is_valid("CS50P")


def test_number_in_the_middle():
    assert not is_valid("AB1CD")
    assert not is_valid("AB12CD")


# rule 3: first number cannot be zero
def test_first_number_is_zero():
    assert not is_valid("CS05")
    assert not is_valid("AAA0")
    assert not is_valid("CS0")


def test_zero_after_a_nonzero_digit_is_allowed():
    assert is_valid("CS10")
    assert is_valid("AB100")


# rule 4: no punctuation or spaces
def test_period():
    assert not is_valid("PI3.14")
    assert not is_valid("CS.50")


def test_space():
    assert not is_valid("PI 314")
    assert not is_valid("CS 50")


def test_other_punctuation():
    assert not is_valid("CS-50")
    assert not is_valid("CS_50")
    assert not is_valid("HI!")
    assert not is_valid("AB?")


def test_punctuation_only():
    assert not is_valid("!?")


# case
def test_lowercase_letters():
    assert is_valid("cs50")
    assert is_valid("abc")


def test_mixed_case():
    assert is_valid("Cs50")


# valid plates from the problem description
def test_examples_from_the_problem():
    assert is_valid("CS50")
    assert is_valid("ECTO88")
    assert is_valid("NRVOUS")
    assert not is_valid("H")
    assert not is_valid("OUTATIME")
    assert not is_valid("CS05")
