from enum import Enum
from typing import Tuple


class Action(Enum):
    MOVE_UP = (0, -1)
    MOVE_LEFT = (-1, 0)
    MOVE_DOWN = (0, 1)
    MOVE_RIGHT = (1, 0)
    WAIT = (0, 0)
    QUIT = None


class InputHandler:
    def __init__(self):
        self._key_map = {
            'w': Action.MOVE_UP,
            'a': Action.MOVE_LEFT,
            's': Action.MOVE_DOWN,
            'd': Action.MOVE_RIGHT,
            'W': Action.MOVE_UP,
            'A': Action.MOVE_LEFT,
            'S': Action.MOVE_DOWN,
            'D': Action.MOVE_RIGHT,
            '\x1b': Action.QUIT,
        }

    def get_direction(self, key: str = None) -> Tuple[int, int]:
        """Get movement direction from key input. Returns (dx, dy) tuple or None."""
        if key is None:
            return None
        action = self.handle_input(key)
        if action == Action.QUIT:
            return None
        if action:
            return action.value
        return None

    def handle_input(self, key: str) -> Action:
        return self._key_map.get(key, None)
