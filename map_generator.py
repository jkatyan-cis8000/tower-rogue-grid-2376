"""Map generator module for procedural dungeon generation."""

import random
from collections import deque
from typing import List, Tuple, Optional

from grid import Map, Tile, GRID_WIDTH, GRID_HEIGHT


def generate_dungeon() -> Map:
    """Generate a random dungeon map with guaranteed path from start to door.
    
    Returns:
        Map: Generated dungeon map with walls, floors, start, door, monsters, and chests.
    """
    map_obj = Map()
    
    for x in range(GRID_WIDTH):
        for y in range(GRID_HEIGHT):
            if random.random() < 0.30:
                map_obj.place_tile(x, y, Tile.WALL)
            else:
                map_obj.place_tile(x, y, Tile.FLOOR)
    
    start_pos = (2, 2)
    door_pos = _find_far_position(map_obj, start_pos, min_distance=20)
    
    map_obj.place_tile(start_pos[0], start_pos[1], Tile.START)
    map_obj.place_tile(door_pos[0], door_pos[1], Tile.DOOR)
    
    if not ensure_path(map_obj, start_pos, door_pos):
        generate_random_path(map_obj, start_pos, door_pos)
    
    num_monsters = random.randint(5, 10)
    num_chests = random.randint(2, 4)
    
    _place_entities(map_obj, num_monsters, num_chests, start_pos, door_pos)
    
    return map_obj


def ensure_path(map_obj: Map, start_pos: Tuple[int, int], door_pos: Tuple[int, int]) -> bool:
    """Check if a path exists between start and door positions using BFS.
    
    Args:
        map_obj: The map to check.
        start_pos: Starting position (x, y).
        door_pos: Door position (x, y).
    
    Returns:
        bool: True if path exists, False otherwise.
    """
    path = _bfs_find_path(map_obj, start_pos, door_pos)
    return path is not None


def generate_random_path(map_obj: Map, start_pos: Tuple[int, int], door_pos: Tuple[int, int]) -> None:
    """Carve a path from start to door by converting walls to floors.
    
    Args:
        map_obj: The map to modify.
        start_pos: Starting position (x, y).
        door_pos: Door position (x, y).
    """
    path = _bfs_find_path(map_obj, start_pos, door_pos)
    
    if path is None:
        path = _generate_manual_path(map_obj, start_pos, door_pos)
    
    if path:
        for x, y in path:
            if map_obj.grid[x][y] == Tile.WALL:
                map_obj.place_tile(x, y, Tile.FLOOR)


def _bfs_find_path(map_obj: Map, start: Tuple[int, int], goal: Tuple[int, int]) -> Optional[List[Tuple[int, int]]]:
    """Find shortest path using BFS algorithm.
    
    Args:
        map_obj: The map to search.
        start: Starting position (x, y).
        goal: Goal position (x, y).
    
    Returns:
        List of positions from start to goal, or None if no path exists.
    """
    queue = deque([(start, [start])])
    visited = {start}
    
    while queue:
        (x, y), path = queue.popleft()
        
        if (x, y) == goal:
            return path
        
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            nx, ny = x + dx, y + dy
            
            if (0 <= nx < GRID_WIDTH and 0 <= ny < GRID_HEIGHT and 
                (nx, ny) not in visited and map_obj.is_passable(nx, ny)):
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))
    
    return None


def _generate_manual_path(map_obj: Map, start: Tuple[int, int], goal: Tuple[int, int]) -> List[Tuple[int, int]]:
    """Generate a manual path by moving step by step toward the goal.
    
    Args:
        map_obj: The map to modify.
        start: Starting position (x, y).
        goal: Goal position (x, y).
    
    Returns:
        List of positions from start to goal.
    """
    path = [start]
    x, y = start
    
    while (x, y) != goal:
        if x < goal[0]:
            x += 1
        elif x > goal[0]:
            x -= 1
        elif y < goal[1]:
            y += 1
        elif y > goal[1]:
            y -= 1
        
        path.append((x, y))
    
    for px, py in path:
        if map_obj.grid[px][py] == Tile.WALL:
            map_obj.place_tile(px, py, Tile.FLOOR)
    
    return path


def _find_far_position(map_obj: Map, start_pos: Tuple[int, int], min_distance: int) -> Tuple[int, int]:
    """Find a position far enough from start position.
    
    Args:
        map_obj: The map to search.
        start_pos: Starting position (x, y).
        min_distance: Minimum Manhattan distance required.
    
    Returns:
        A position that is at least min_distance away from start.
    """
    attempts = 0
    max_attempts = 1000
    
    while attempts < max_attempts:
        x = random.randint(10, GRID_WIDTH - 10)
        y = random.randint(10, GRID_HEIGHT - 10)
        
        distance = abs(x - start_pos[0]) + abs(y - start_pos[1])
        
        if distance >= min_distance and map_obj.grid[x][y] == Tile.FLOOR:
            return (x, y)
        
        attempts += 1
    
    return (GRID_WIDTH - 3, GRID_HEIGHT - 3)


def _place_entities(map_obj: Map, num_monsters: int, num_chests: int, 
                    start_pos: Tuple[int, int], door_pos: Tuple[int, int]) -> None:
    """Place monsters and chests on the map.
    
    Args:
        map_obj: The map to place entities on.
        num_monsters: Number of monsters to place.
        num_chests: Number of chests to place.
        start_pos: Starting position to avoid.
        door_pos: Door position to avoid.
    """
    occupied = {start_pos, door_pos}
    
    for _ in range(num_monsters):
        pos = _find_free_position(map_obj, occupied, start_pos, door_pos)
        if pos:
            occupied.add(pos)
            map_obj.place_tile(pos[0], pos[1], Tile.FLOOR)
    
    for _ in range(num_chests):
        pos = _find_free_position(map_obj, occupied, start_pos, door_pos)
        if pos:
            occupied.add(pos)
            map_obj.place_tile(pos[0], pos[1], Tile.FLOOR)


def _find_free_position(map_obj: Map, occupied: set, start_pos: Tuple[int, int], 
                        door_pos: Tuple[int, int]) -> Optional[Tuple[int, int]]:
    """Find a free floor position not occupied by other entities.
    
    Args:
        map_obj: The map to search.
        occupied: Set of occupied positions.
        start_pos: Start position to avoid.
        door_pos: Door position to avoid.
    
    Returns:
        A free position, or None if no free position found.
    """
    for _ in range(100):
        x = random.randint(0, GRID_WIDTH - 1)
        y = random.randint(0, GRID_HEIGHT - 1)
        
        pos = (x, y)
        
        if (map_obj.grid[x][y] == Tile.FLOOR and 
            pos not in occupied and 
            pos != start_pos and 
            pos != door_pos):
            return pos
    
    return None
