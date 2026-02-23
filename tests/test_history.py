import pytest
import pandas as pd
import os
from pandas.testing import assert_frame_equal
from app.history import HistoryManager, Observer, AutoSaver
from app.calculation import Calculation
from app.calculator_memento import Memento

# Mock Observer for testing notifications
class MockObserver(Observer):
    def __init__(self):
        self.notified = False

    def update(self, subject):
        self.notified = True

@pytest.fixture
def history_manager(tmp_path):
    # Use pytest's tmp_path fixture for safe file I/O testing
    test_file = tmp_path / "test_history.csv"
    return HistoryManager(str(test_file))

def test_history_initialization(history_manager):
    assert history_manager.get_history().empty
    assert list(history_manager.get_history().columns) == ['a', 'op', 'b', 'result']

def test_add_calculation_and_notify(history_manager):
    mock_obs = MockObserver()
    history_manager.attach(mock_obs)
    
    calc = Calculation(5.0, 3.0, '+', 8.0)
    history_manager.add_calculation(calc)
    
    df = history_manager.get_history()
    assert len(df) == 1
    assert df.iloc[0]['result'] == 8.0
    assert mock_obs.notified is True

def test_clear_history(history_manager):
    calc = Calculation(5.0, 3.0, '+', 8.0)
    history_manager.add_calculation(calc)
    history_manager.clear()
    
    assert history_manager.get_history().empty

def test_save_and_load_csv(history_manager):
    calc1 = Calculation(10.0, 2.0, '/', 5.0)
    calc2 = Calculation(2.0, 3.0, '^', 8.0)
    
    history_manager.add_calculation(calc1)
    history_manager.add_calculation(calc2)
    history_manager.save_to_csv()
    
    assert os.path.exists(history_manager.file_path)
    
    # Create a new manager pointing to the same file to test loading
    new_manager = HistoryManager(history_manager.file_path)
    new_manager.load_from_csv()
    
    assert_frame_equal(history_manager.get_history(), new_manager.get_history(), check_dtype=False)

def test_memento_create_and_restore(history_manager):
    calc = Calculation(4.0, 2.0, '*', 8.0)
    history_manager.add_calculation(calc)
    
    # Create memento of current state
    memento = history_manager.create_memento()
    
    # Alter the state
    history_manager.clear()
    assert history_manager.get_history().empty
    
    # Restore from memento
    history_manager.restore(memento)
    df = history_manager.get_history()
    assert len(df) == 1
    assert df.iloc[0]['result'] == 8.0

def test_restore_none_memento(history_manager):
    # Restoring a None memento should not crash and should not alter state
    history_manager.restore(None)
    assert history_manager.get_history().empty

def test_autosaver_update(history_manager):
    autosaver = AutoSaver()
    history_manager.attach(autosaver)
    
    calc = Calculation(1.0, 1.0, '+', 2.0)
    history_manager.add_calculation(calc) # This triggers notify -> AutoSaver.update -> save_to_csv
    
    assert os.path.exists(history_manager.file_path)