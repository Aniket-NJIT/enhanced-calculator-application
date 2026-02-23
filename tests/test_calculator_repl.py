import pytest
import os
from app.calculator_repl import CalculatorFacade

@pytest.fixture
def facade():
    # Setup isolated environment
    os.environ["HISTORY_FILE"] = "test_history.csv"
    f = CalculatorFacade()
    yield f
    if os.path.exists("test_history.csv"):
        os.remove("test_history.csv")

def test_execute_calc(facade):
    assert facade.execute_calc("5", "+", "3") == 8.0

def test_repl_commands(facade):
    # Mocking input stream to run through commands for coverage
    inputs = [
        "", "help", "5 + 3", "history", "undo", "redo", 
        "clear", "save", "load", "invalid_format", "a + 3", "exit"
    ]
    
    def mock_input(prompt):
        return inputs.pop(0)
    
    facade.start_repl(input_func=mock_input)
    assert len(inputs) == 0 # Ensures all mocked inputs were processed

def test_repl_undo_redo_empty(facade):
    inputs = ["undo", "redo", "exit"]
    def mock_input(prompt): return inputs.pop(0)
    facade.start_repl(input_func=mock_input)