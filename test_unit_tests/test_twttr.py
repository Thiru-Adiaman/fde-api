import pytest
from twttr import shorten


# vowels are removed
def test_lowercase_vowels():
    assert shorten("everbrook academy") == "vrbrk cdmy"


def test_uppercase_vowels():
    assert shorten("LOREWOOD GROVE ELEMENTARY") == "LRWD GRV LMNTRY"


def test_mixed_case():
    assert shorten("Small Business") == "Smll Bsnss"


def test_twitter():
    assert shorten("Twitter") == "Twttr"


def test_every_vowel_lowercase():
    assert shorten("aeiou") == ""


def test_every_vowel_uppercase():
    assert shorten("AEIOU") == ""


def test_every_vowel_mixed_case():
    assert shorten("aEiOu") == ""


# letters that are not vowels stay, including y
def test_y_is_kept():
    assert shorten("rhythm") == "rhythm"
    assert shorten("Sky") == "Sky"


def test_no_vowels():
    assert shorten("BCDFG") == "BCDFG"


def test_case_of_kept_letters_is_unchanged():
    assert shorten("Hello") == "Hll"
    assert shorten("hELLO") == "hLL"


# numbers, punctuation and spaces stay
def test_numbers_are_kept():
    assert shorten("CS50") == "CS50"
    assert shorten("2024 is here") == "2024 s hr"


def test_punctuation_is_kept():
    assert shorten("What's your name?") == "Wht's yr nm?"


def test_special_characters():
    assert shorten("Windows_And_Mac_Laptops!") == "Wndws_nd_Mc_Lptps!"


def test_spaces_are_kept():
    assert shorten("a b c") == " b c"


def test_only_punctuation():
    assert shorten("!?.,") == "!?.,"


# edge cases
def test_empty_string():
    assert shorten("") == ""


def test_single_vowel():
    assert shorten("a") == ""


def test_single_consonant():
    assert shorten("z") == "z"


def test_long_sentence():
    assert shorten("The quick brown fox jumps over the lazy dog") == "Th qck brwn fx jmps vr th lzy dg"


# the function returns a string and does not change its input
def test_returns_a_string():
    assert isinstance(shorten("hello"), str)
    assert isinstance(shorten(""), str)