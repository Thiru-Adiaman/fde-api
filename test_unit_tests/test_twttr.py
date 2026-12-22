import pytest
from twttr import shorten

def test_capital_words():
    assert shorten("LOREWOOD GROVE ELEMENTARY") == "LRWD GRV LMNTRY"

def test_small_words():
    assert shorten("everbrook academy") == "vrbrk cdmy"
    
def test_mix_words():
    assert shorten("Small Business") == "Smll Bsnss"

def test_words_with_special_chars():
    assert shorten("Windows_And_Mac_Laptops!") == "Wndws_nd_Mc_Lptps!"