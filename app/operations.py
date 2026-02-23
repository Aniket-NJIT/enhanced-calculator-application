from abc import ABC, abstractmethod
from app.exceptions import InvalidOperationError, DivisionByZeroError

# Strategy Pattern
class OperationStrategy(ABC):
    @abstractmethod
    def execute(self, a: float, b: float) -> float:
        pass  # pragma: no cover

class Add(OperationStrategy):
    def execute(self, a: float, b: float) -> float: return a + b

class Subtract(OperationStrategy):
    def execute(self, a: float, b: float) -> float: return a - b

class Multiply(OperationStrategy):
    def execute(self, a: float, b: float) -> float: return a * b

class Divide(OperationStrategy):
    def execute(self, a: float, b: float) -> float:
        # LBYL Paradigm: Look Before You Leap (checking before dividing)
        if b == 0:
            raise DivisionByZeroError("Cannot divide by zero.")
        return a / b

class Power(OperationStrategy):
    def execute(self, a: float, b: float) -> float: return a ** b

class Root(OperationStrategy):
    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise DivisionByZeroError("Root index cannot be zero.")
        return a ** (1 / b)

# Factory Pattern
class OperationFactory:
    _operations = {
        '+': Add(), '-': Subtract(), '*': Multiply(),
        '/': Divide(), '^': Power(), 'root': Root()
    }

    @classmethod
    def get_operation(cls, op_str: str) -> OperationStrategy:
        if op_str not in cls._operations:
            raise InvalidOperationError(f"Operation '{op_str}' not supported.")
        return cls._operations[op_str]
