import pytest
from app.exceptions import (
    CalculatorException, 
    InvalidOperationError, 
    DivisionByZeroError, 
    InvalidInputError
)

def test_calculator_exception_base():
    with pytest.raises(CalculatorException, match="Base error"):
        raise CalculatorException("Base error")

def test_invalid_operation_error():
    with pytest.raises(InvalidOperationError, match="Bad op"):
        raise InvalidOperationError("Bad op")

def test_division_by_zero_error():
    with pytest.raises(DivisionByZeroError, match="Zero div"):
        raise DivisionByZeroError("Zero div")

def test_invalid_input_error():
    with pytest.raises(InvalidInputError, match="Bad input"):
        raise InvalidInputError("Bad input")