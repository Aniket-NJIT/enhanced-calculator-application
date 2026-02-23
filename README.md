# Advanced Python Calculator

A sophisticated, modular command-line calculator built with Python. This application demonstrates advanced software engineering practices, including Object-Oriented Design (OOD) patterns, robust error handling, persistent data management using `pandas`, and a fully automated CI/CD pipeline enforcing 100% test coverage.

## Features

* **Interactive REPL Interface:** A continuous Read-Eval-Print Loop for seamless user interaction.
* **Advanced Arithmetic:** Supports addition (`+`), subtraction (`-`), multiplication (`*`), division (`/`), exponentiation (`^`), and nth roots (`root`).
* **Design Patterns Implemented:**
  * **Strategy Pattern:** Interchangeable execution of arithmetic operations.
  * **Factory Pattern:** Dynamic instantiation of operation objects.
  * **Observer Pattern:** Event-driven automatic saving of calculation history.
  * **Memento Pattern:** Robust state management enabling infinite `undo` and `redo` functionality.
  * **Facade Pattern:** Simplified interface orchestrating complex underlying subsystems.
* **Data Management:** Leverages `pandas` to store, manipulate, and seamlessly persist calculation history to a CSV file.
* **Automated CI/CD:** Integrated GitHub Actions workflow that automatically runs unit tests and enforces a strict 100% code coverage requirement on every push.

---

## Prerequisites

* **Python:** 3.10 or higher (Tested on 3.12)
* **Git:** For version control

---

## Setup & Installation

**1. Clone the Repository**
Clone the repository and change the directory:
    ```bash
    git clone git@github.com:Aniket-NJIT/enhanced-calculator-application.git
    cd enhanced-calculator-application
```

**2. Create and Activate Virtual environment**

- Mac/Linux
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```
- Windows
    ```bash
    python -m venv venv
    vevn\Scripts\activate
    ```

**3. Install Dependencies**
Install the required packages:
    ```bash
    pip install pandas python-dotenv pytest pytest-cov
    ```

**4. Environment Configuration**
The application uses the dotenv library to manage environment variables.
Create a file named .env in the root directory of the project and add your preferred history file path: HISTORY_FILE=history.csv


## Usage Instructions
To launch the calculator's interactive REPL, run the following command from the root directory:
    ```bash
    python -m app.calculator_repl
    ```

### Calculating
Enter calculations using the format: <Number> <Operator> <Number>

1. Addition: 5 + 3

2. Subtraction: 10 - 4

3. Multiplication: 6 * 7

4. Division: 20 / 4

5. Power/Exponent: 2 ^ 3

6. Root: 16 root 2 (calculates the square root of 16)

### REPL Commands
Type any of the following commands directly into the prompt:

- history: View a tabular output of all calculations performed in the current session (powered by pandas).

- undo: Revert the application state to before the last calculation or clear action.

- redo: Step forward in the history state if an undo was previously performed.

- clear: Wipe the current calculation history from memory.

- save: Manually save the current history to your configured CSV file (Note: Auto-saving is also active).

- load: Manually reload history from the CSV file.

- help: Display a list of available commands and formatting instructions.

- exit: Safely terminate the application.

--- 

## Testing & Coverage
This project utilizes pytest for unit and parameterized testing, boasting 100% branch and line coverage.

Run the test suite:
    ```bash
    pytest tests/
    ```

Run the test suite and generate a coverage report:
    ```bash
    pytest --cov=app tests/
    coverage report -m
    ```