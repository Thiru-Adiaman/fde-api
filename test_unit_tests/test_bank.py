import pytest
from bank import value

def test_sentence_starts_with_hello():
    assert value("Hello, I am a your banker") == "$0"

def test_sentence_starts_with_h_but_not_hello():
    assert value("Hi, I am a your banker") == "$20"

def test_sentence_starts_without_h_or_hello():
    assert value("Good Morning, I am a your banker") == "$100"
    
def test_uppercase():
    assert value("HELLO") == "$0"

def test_leading_whitespace():
    assert value("   Hello") == "$0"

def test_hey_is_not_hello():
    assert value("hey there") == "$20"

def test_empty_string():
    assert value("") == "$100"