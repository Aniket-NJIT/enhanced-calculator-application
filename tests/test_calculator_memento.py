import pytest
from app.calculator_memento import Memento, Caretaker

def test_memento_state():
    state_data = {"val": 42}
    memento = Memento(state_data)
    assert memento.get_state() == state_data

@pytest.fixture
def caretaker():
    return Caretaker()

def test_caretaker_initial_undo_redo(caretaker):
    # Cannot undo or redo when history is empty
    assert caretaker.undo() is None
    assert caretaker.redo() is None

def test_caretaker_save_and_undo(caretaker):
    caretaker.save(Memento("State 1"))
    caretaker.save(Memento("State 2"))
    
    # Current index is at "State 2", undo should return "State 1"
    memento = caretaker.undo()
    assert memento is not None
    assert memento.get_state() == "State 1"

def test_caretaker_redo(caretaker):
    caretaker.save(Memento("State 1"))
    caretaker.save(Memento("State 2"))
    
    caretaker.undo()  # Back to State 1
    memento = caretaker.redo()  # Forward to State 2
    
    assert memento is not None
    assert memento.get_state() == "State 2"

def test_caretaker_discard_forward_history(caretaker):
    caretaker.save(Memento("State 1"))
    caretaker.save(Memento("State 2"))
    caretaker.undo()  # Back to State 1
    
    # Saving a new state should discard "State 2"
    caretaker.save(Memento("State 3"))
    
    # Redo should now return None because we are at the end of the new timeline
    assert caretaker.redo() is None
    
    # Undo should take us back to State 1
    assert caretaker.undo().get_state() == "State 1"