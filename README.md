# Advanced Python Calculator

A sophisticated, modular calculator utilizing advanced Object-Oriented Design Patterns, persistent data storage via `pandas`, and a 100% test-driven architecture.

## Features
* **REPL Interface:** Interactive command-line usage.
* **Design Patterns:** Factory, Strategy, Observer, Memento, and Facade.
* **History Management:** Fully integrates `pandas` to auto-save to CSV.
* **Undo/Redo:** Infinite undo/redo capabilities utilizing the Memento pattern.

## Setup
1. `python -m venv venv`
2. `source venv/bin/activate`
3. `pip install -r requirements.txt` (or install `pandas`, `pytest`, `pytest-cov`, `python-dotenv`)
4. Create a `.env` file to customize settings (e.g., `HISTORY_FILE=my_history.csv`).

## Usage
Run the REPL via:
`python -m app.calculator_repl`