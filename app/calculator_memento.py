class Memento:
    def __init__(self, state):
        self._state = state

    def get_state(self):
        return self._state

class Caretaker:
    def __init__(self):
        self._history_states = []
        self._current_index = -1

    def save(self, memento: Memento):
        # Discard forward redo states if a new action is taken
        self._history_states = self._history_states[:self._current_index + 1]
        self._history_states.append(memento)
        self._current_index += 1

    def undo(self) -> Memento:
        if self._current_index > 0:
            self._current_index -= 1
            return self._history_states[self._current_index]
        return None

    def redo(self) -> Memento:
        if self._current_index < len(self._history_states) - 1:
            self._current_index += 1
            return self._history_states[self._current_index]
        return None
