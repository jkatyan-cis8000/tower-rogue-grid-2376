# Map Generator Design Document

## Overview

The `map_generator.py` module implements procedural dungeon generation for a roguelike game inspired by Tower of the Sorcerer. It ensures that every generated map has a guaranteed path from the starting position to the door, enabling the player to always complete the level.

## Core Functions

### `generate_dungeon() -> Map`

Generates a complete dungeon map with the following characteristics:

1. **Random Wall/Floor Generation**: Creates an 80x80 grid with approximately 30% walls distributed randomly
2. **Start Position**: Places the START tile at coordinate (2, 2)
3. **Door Position**: Finds a door position at least 20 tiles away (Manhattan distance) from start
4. **Path Guarantee**: Ensures there's always a walkable path from START to DOOR
5. **Entity Placement**: Adds 5-10 monsters and 2-4 treasure chests

**Algorithm**:
```
1. Initialize empty map
2. Fill with random tiles (30% walls, 70% floors)
3. Place START at (2, 2)
4. Find DOOR position far from START (≥20 tiles)
5. Place DOOR at chosen position
6. Verify path exists using BFS
7. If no path, carve one using BFS result or manual generation
8. Place monsters (5-10) and chests (2-4) on floor tiles
9. Return completed map
```

### `ensure_path(map, start_pos, door_pos) -> bool`

Verifies that a path exists between the start and door positions using Breadth-First Search (BFS).

**Implementation Details**:
- Uses BFS algorithm for finding the shortest path
- Explores all 4 cardinal directions (up, down, left, right)
- Only considers passable tiles (FLOOR, DOOR, START, EMPTY)
- Returns True if path exists, False otherwise

**Path Checking Logic**:
```
1. Initialize queue with start position and path [start]
2. Mark start as visited
3. While queue not empty:
   a. Dequeue current position and path
   b. If current == goal, return path
   c. For each neighbor (4 directions):
      - Check bounds and not visited and passable
      - Mark visited and enqueue with updated path
4. Return None if queue empty (no path found)
```

### `generate_random_path(map, start_pos, door_pos) -> None`

Carves a walkable path from start to door by converting walls to floors. This function is called when `ensure_path` returns False.

**Two-Phase Approach**:

1. **BFS Attempt**: First tries to find an existing path using BFS. If one exists but wasn't detected, it carves that path.

2. **Manual Path Generation**: If BFS finds no path, generates a manual path by:
   - Moving horizontally toward the goal until aligned
   - Then moving vertically toward the goal
   - Converting all walls along this path to floors

**Example**:
```
Start at (2, 2), Door at (50, 40)
1. Move right from x=2 to x=50 (same y=2)
2. Move down from y=2 to y=40 (same x=50)
3. All walls along this path become floors
```

## Helper Functions

### `_bfs_find_path(map_obj, start, goal) -> Optional[List[Tuple[int, int]]]`

Breadth-First Search implementation for pathfinding.

**Data Structures**:
- `queue`: Deque storing (position, path_so_far) tuples
- `visited`: Set tracking explored positions to avoid cycles

**Time Complexity**: O(W × H) where W and H are grid dimensions
**Space Complexity**: O(W × H) for visited set and queue

### `_find_far_position(map_obj, start_pos, min_distance) -> Tuple[int, int]`

Finds a suitable door position far from the start position.

**Algorithm**:
- Randomly samples positions in a bounded area (10-70 on both axes)
- Uses Manhattan distance (|x1-x2| + |y1-y2|)
- Rejects positions within 20 tiles of start
- Falls back to (77, 77) if no suitable position found after 1000 attempts

### `_place_entities(map_obj, num_monsters, num_chests, start_pos, door_pos)`

Places monsters and chests on the map while avoiding:
- Start position
- Door position
- Other already-placed entities

### `_find_free_position(map_obj, occupied, start_pos, door_pos)`

Finds an unoccupied floor tile for entity placement.

**Algorithm**:
- Attempts up to 100 random positions
- Checks tile is FLOOR and not in occupied set
- Returns None if no free position found

## Constraints and Trade-offs

### Wall Density
- **30% walls** provides a balance between challenge and playability
- Higher density makes navigation difficult
- Lower density reduces game challenge

### Path Guarantee
- **BFS ensures shortest path** when one exists
- **Manual path fallback** guarantees progress even in heavily walled areas
- Trade-off: Manual paths are not optimal but always work

### Entity Spacing
- Monsters and chests avoid start/door areas
- No two entities share the same position
- Limited attempts (100) per entity to avoid infinite loops

### Map Size
- **80x80 grid** provides ample space for:
  - 10 monsters + 4 chests + player + door
  - Multiple possible routes
  - Interesting level layouts

## Testing Considerations

The module should be tested for:
1. Path existence between random start/door pairs
2. Wall density approximation (30% ± tolerance)
3. Minimum distance enforcement (≥20 tiles)
4. Entity placement counts (5-10 monsters, 2-4 chests)
5. Edge cases (extreme wall distributions)

## Future Enhancements

Potential improvements:
1. **Room-based generation**: Add rooms and corridors instead of purely random walls
2. **Multiple paths**: Create more interesting layouts with alternative routes
3. **Difficulty scaling**: Adjust wall density based on level number
4. **Thematic variation**: Different room types (caves, dungeons, ruins)
5. **Path quality**: Optimize carved paths to be more direct
