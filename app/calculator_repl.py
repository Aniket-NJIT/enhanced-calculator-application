import sys
from app.calculator_config import Config
from app.history import HistoryManager, AutoSaver
from app.calculator_memento import Caretaker
from app.operations import OperationFactory
from app.input_validators import validate_number
from app.calculation import Calculation
from app.exceptions import CalculatorException

class CalculatorFacade:
    def __init__(self):
        self.config = Config()
        self.history = HistoryManager(self.config.history_file)
        self.history.attach(AutoSaver())
        self.caretaker = Caretaker()
        self.history.load_from_csv()
        self.caretaker.save(self.history.create_memento())

    def execute_calc(self, a_str: str, op_str: str, b_str: str):
        a = validate_number(a_str)
        b = validate_number(b_str)
        strategy = OperationFactory.get_operation(op_str)
        result = strategy.execute(a, b)
        
        calc = Calculation(a, b, op_str, result)
        self.history.add_calculation(calc)
        self.caretaker.save(self.history.create_memento())
        return result

    def start_repl(self, input_func=input):
        print("Advanced Calculator REPL. Type 'help' for commands.")
        while True:
            try:
                user_input = input_func("calc> ").strip().split()
            except EOFError: # pragma: no cover
                break

            if not user_input:
                continue

            cmd = user_input[0].lower()

            try:
                if cmd == "exit":
                    print("Goodbye!")
                    break
                elif cmd == "help":
                    print("Commands: exit, help, history, clear, undo, redo, save, load")
                    print("Calculate: <number> <operator> <number> (e.g., 5 + 3)")
                elif cmd == "history":
                    print(self.history.get_history())
                elif cmd == "clear":
                    self.history.clear()
                    self.caretaker.save(self.history.create_memento())
                    print("History cleared.")
                elif cmd == "undo":
                    state = self.caretaker.undo()
                    if state:
                        self.history.restore(state)
                        print("Undo successful.")
                    else:
                        print("Nothing to undo.")
                elif cmd == "redo":
                    state = self.caretaker.redo()
                    if state:
                        self.history.restore(state)
                        print("Redo successful.")
                    else:
                        print("Nothing to redo.")
                elif cmd == "save":
                    self.history.save_to_csv()
                    print("Saved to CSV.")
                elif cmd == "load":
                    self.history.load_from_csv()
                    self.caretaker.save(self.history.create_memento())
                    print("Loaded from CSV.")
                elif len(user_input) == 3:
                    res = self.execute_calc(user_input[0], user_input[1], user_input[2])
                    print(f"Result: {res}")
                else:
                    print("Invalid format. Use: <number> <op> <number>")
            except CalculatorException as e:
                print(f"Error: {e}")

if __name__ == "__main__": # pragma: no cover
    app = CalculatorFacade()
    app.start_repl()
