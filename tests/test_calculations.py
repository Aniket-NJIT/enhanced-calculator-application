import pytest
from app.calculation import Calculation

def test_calculation_instantiation():
    calc = Calculation(5.0, 3.0, '+', 8.0)
    assert calc.a == 5.0
    assert calc.b == 3.0
    assert calc.op == '+'
    assert calc.result == 8.0

def test_calculation_to_dict():
    calc = Calculation(10.0, 2.0, '/', 5.0)
    expected = {'a': 10.0, 'op': '/', 'b': 2.0, 'result': 5.0}
    assert calc.to_dict() == expected