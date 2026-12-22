import pytest
from nutrition import get_calories

def test_get_item_in_dict():
    assert get_calories("Apple") == "Calories: 130"
    
    
def test_get_item_not_in_dict():
    assert get_calories("Pizza") == None
