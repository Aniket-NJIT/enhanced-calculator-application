class CalculatorException(Exception):
    pass

class InvalidOperationError(CalculatorException):
    pass

class DivisionByZeroError(CalculatorException):
    pass

class InvalidInputError(CalculatorException):
    pass
