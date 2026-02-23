import pytest
from app.input_validators import validate_number
from app.exceptions import InvalidInputError

def test_valid_number():
    assert validate_number("5.5") == 5.5

def test_invalid_number():
    with pytest.raises(InvalidInputError):
        validate_number("abc")