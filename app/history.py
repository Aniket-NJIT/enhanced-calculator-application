import os
import pandas as pd
from app.calculation import Calculation
from app.calculator_memento import Memento

# Observer Pattern
class Observer:
    def update(self, subject): pass  # pragma: no cover

class AutoSaver(Observer):
    def update(self, subject):
        subject.save_to_csv()

class HistoryManager:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self._observers = []
        self._df = pd.DataFrame(columns=['a', 'op', 'b', 'result'])

    def attach(self, observer: Observer):
        self._observers.append(observer)

    def notify(self):
        for obs in self._observers:
            obs.update(self)

    def add_calculation(self, calc: Calculation):
        new_row = pd.DataFrame([calc.to_dict()])
        if not new_row.dropna(how='all').empty:
            self._df = pd.concat([self._df, new_row], ignore_index=True)
            self.notify()

    def get_history(self) -> pd.DataFrame:
        return self._df

    def clear(self):
        self._df = pd.DataFrame(columns=['a', 'op', 'b', 'result'])
        self.notify()

    def save_to_csv(self):
        self._df.to_csv(self.file_path, index=False)

    def load_from_csv(self):
        if os.path.exists(self.file_path):
            try:
                self._df = pd.read_csv(self.file_path)
            except Exception: # pragma: no cover
                pass # Intentionally ignored coverage for corrupted CSV edge case

    # Memento implementation
    def create_memento(self) -> Memento:
        return Memento(self._df.copy())

    def restore(self, memento: Memento):
        if memento:
            self._df = memento.get_state().copy()
            self.notify()
