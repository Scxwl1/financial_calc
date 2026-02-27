import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from calculator import calculate_simple_interest, calculate_compound_interest, calculate_tax

def test_simple_interest_normal():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(500, 10, 1) == 50.0

def test_simple_interest_zero():
    assert calculate_simple_interest(0, 5, 2) == 0
    assert calculate_simple_interest(1000, 0, 2) == 0
    assert calculate_simple_interest(1000, 5, 0) == 0

def test_simple_interest_negative():
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, -5, 2)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, 5, -2)

def test_compound_interest_normal():
    assert abs(calculate_compound_interest(1000, 5, 2) - 1102.5) < 1e-9
    assert abs(calculate_compound_interest(1000, 5, 2, 4) - 1104.49) < 1e-2

def test_compound_interest_zero():
    assert calculate_compound_interest(0, 5, 2) == 0
    assert calculate_compound_interest(1000, 0, 2) == 1000
    assert calculate_compound_interest(1000, 5, 0) == 1000

def test_compound_interest_negative():
    with pytest.raises(ValueError):
        calculate_compound_interest(-100, 5, 2)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, -5, 2)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 5, -2)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 5, 2, -1)

def test_tax_normal():
    assert calculate_tax(1000, 13) == 130.0
    assert calculate_tax(500, 20) == 100.0

def test_tax_zero():
    assert calculate_tax(0, 13) == 0
    assert calculate_tax(1000, 0) == 0

def test_tax_negative():
    with pytest.raises(ValueError):
        calculate_tax(-100, 13)
    with pytest.raises(ValueError):
        calculate_tax(100, -5)
    with pytest.raises(ValueError):
        calculate_tax(100, 101)
