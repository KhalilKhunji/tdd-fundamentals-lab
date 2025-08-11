import pytest
from converter import convert_currency

def test_convert_currency():
    assert convert_currency(100, "USD", "BHD") == 37.8

def test_conversion_unsupported():
    with pytest.raises(ValueError, match="Conversion from ZZZ to AAA not feasible."):
        convert_currency(800, "ZZZ", "AAA")

def test_conversion_rounded():
    conversion = convert_currency(2358927, "USD", "BHD")
    assert conversion == round(conversion, 2)
    assert conversion == 891674.41


