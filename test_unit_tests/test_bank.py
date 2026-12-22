import pytest
from bank import value

def test_sentence_starts_with_hello():
    assert value("Hello, I am a your banker") == "$0"

def test_sentence_starts_with_h_but_not_hello():
    assert value("Hi, I am a your banker") == "$20"

def test_sentence_starts_without_h_or_hello():
    assert value("Good Morning, I am a your banker") == "$100"