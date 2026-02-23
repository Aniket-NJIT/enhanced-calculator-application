import pytest
from app.operations import OperationFactory, Add, Subtract, Multiply, Divide, Power, Root
from app.exceptions import InvalidOperationError, DivisionByZeroError

@pytest.mark.parametrize("a, b, expected", [(2, 3, 5), (-1, 1, 0), (0, 0, 0)])
def test_addition(a, b, expected):
    assert Add().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(5, 3, 2), (0, 5, -5)])
def test_subtraction(a, b, expected):
    assert Subtract().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(2, 3, 6), (-2, 3, -6)])
def test_multiplication(a, b, expected):
    assert Multiply().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(6, 3, 2.0), (5, 2, 2.5)])
def test_division(a, b, expected):
    assert Divide().execute(a, b) == expected

def test_division_by_zero():
    with pytest.raises(DivisionByZeroError):
        Divide().execute(5, 0)

@pytest.mark.parametrize("a, b, expected", [(2, 3, 8), (4, 0.5, 2)])
def test_power(a, b, expected):
    assert Power().execute(a, b) == expected

@pytest.mark.parametrize("a, b, expected", [(8, 3, 2), (9, 2, 3)])
def test_root(a, b, expected):
    assert Root().execute(a, b) == expected

def test_root_by_zero():
    with pytest.raises(DivisionByZeroError):
        Root().execute(5, 0)

def test_factory_valid():
    assert isinstance(OperationFactory.get_operation('+'), Add)

def test_factory_invalid():
    with pytest.raises(InvalidOperationError):
        OperationFactory.get_operation('%')