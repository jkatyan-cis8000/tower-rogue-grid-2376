from enum import Enum
from typing import List


GRID_WIDTH = 80
GRID_HEIGHT = 80


class Tile(Enum):
    EMPTY = " "
    WALL = "#"
    FLOOR = "."
    DOOR = "D"
    START = "S"


class Map:
    def __init__(self):
        self.grid: List[List[Tile]] = [
            [Tile.EMPTY for _ in range(GRID_HEIGHT)] for _ in range(GRID_WIDTH)
        ]

    def is_passable(self, x: int, y: int) -> bool:
        if x < 0 or x >= GRID_WIDTH or y < 0 or y >= GRID_HEIGHT:
            return False
        return self.grid[x][y] in (Tile.FLOOR, Tile.DOOR, Tile.START, Tile.EMPTY)

    def is_walkable(self, x: int, y: int) -> bool:
        """Alias for is_passable. Returns True if player can move to this tile."""
        return self.is_passable(x, y)

    def place_tile(self, x: int, y: int, tile: Tile) -> None:
        self.grid[x][y] = tile

    def to_string(self) -> str:
        lines = []
        for y in range(GRID_HEIGHT):
            row = []
            for x in range(GRID_WIDTH):
                tile = self.grid[x][y]
                if tile == Tile.WALL:
                    row.append("#")
                elif tile == Tile.FLOOR:
                    row.append(".")
                elif tile == Tile.DOOR:
                    row.append("D")
                elif tile == Tile.START:
                    row.append("S")
                else:
                    row.append(" ")
            lines.append("".join(row))
        return "\n".join(lines)
