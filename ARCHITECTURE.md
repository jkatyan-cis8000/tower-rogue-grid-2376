# Architecture for Tower Roguelike

## Overview
A roguelike dungeon crawler with 80x80 grid, guaranteed path from start to door, monster combat, and treasure HP restoration.

## Modules

### 1. `grid.py` - Map Representation
**Responsibility**: Handle the 80x80 grid, tile types, and map data structures.

**Exports**:
- `GRID_WIDTH = 80`
- `GRID_HEIGHT = 80`
- `Tile` enum: `EMPTY`, `WALL`, `FLOOR`, `DOOR`, `START`
- `Map` class with:
  - `grid: List[List[Tile]]`
  - `generate_empty()` - Create empty grid
  - `is_passable(x, y)` - Check if tile is walkable
  - `place_tile(x, y, tile)` - Set tile at position
  - `to_string()` - Render map for display

### 2. `map_generator.py` - Procedural Map Generation
**Responsibility**: Generate valid dungeon maps with guaranteed path from start to door.

**Exports**:
- `generate_dungeon()` -> `Map`
  - Creates random walls/floors
  - Uses flood fill or similar to ensure connectivity
  - Places start position, door, and validates path
- `ensure_path(map, start_pos, door_pos)` -> bool
  - Uses BFS/DFS to verify path exists
  - Carves paths if needed
- `generate_random_path(map, start_pos, door_pos)` - Carve random path between points

### 3. `entity.py` - Base Entity System
**Responsibility**: Define base classes for game entities (Player, Monster, Chest).

**Exports**:
- `Entity` base class:
  - `x, y: int` - Position
  - `symbol: str` - Display character
- `Player` class:
  - `max_hp, current_hp: int`
  - `move(dx, dy, map)` - Move player
  - `heal(amount)` - Restore HP
- `Monster` class:
  - `name: str`, `hp: int`, `damage: int`
  - `attack(player)` - Deal damage to player
- `TreasureChest` class:
  - `min_heal = 20`, `max_heal = 30`
  - `use(player)` - Restore random HP

### 4. `input_handler.py` - Input Management
**Responsibility**: Handle keyboard input and game state transitions.

**Exports**:
- `InputHandler` class:
  - `get_direction()` -> Tuple[int, int] or None
  - `handle_input(key)` -> Action
  - Supported keys: W, A, S, D (case insensitive)
- `Action` enum: `MOVE_UP`, `MOVE_LEFT`, `MOVE_DOWN`, `MOVE_RIGHT`, `WAIT`, `QUIT`

### 5. `combat.py` - Combat Logic
**Responsibility**: Handle combat resolution between player and monsters.

**Exports**:
- `resolve_combat(player, monster)` -> CombatResult
  - `damage_dealt: int`
  - `monster_dead: bool`
  - `player_dead: bool`
  - `message: str`
- `damage_formula(player, monster)` -> damage
- `check_monster_collision(player, monsters)` -> Optional[Monster]

### 6. `ui.py` - User Interface
**Responsibility**: Render game state and display stats.

**Exports**:
- `UI` class:
  - `render_game(map, player, monsters, chests)` - Draw entire game state
  - `display_stats(player)` - Show HP and stats
  - `display_messages(messages)` - Show combat/log messages
  - `clear_screen()` - Terminal clearing
- `Colors` class for terminal colors if supported

### 7. `game.py` - Main Game Logic
**Responsibility**: Coordinate all components, game loop, level progression.

**Exports**:
- `Game` class:
  - `current_level: int`
  - `player: Player`
  - `monsters: List[Monster]`
  - `chests: List[TreasureChest]`
  - `map: Map`
  - `run()` - Main game loop
  - `next_level()` - Generate new level
  - `update()` - Process one game tick
- `LevelConfig` dataclass for level parameters

## Module Dependencies
```
game.py
├── grid.py
├── map_generator.py
├── entity.py
├── input_handler.py
├── combat.py
└── ui.py

map_generator.py uses grid.py
combat.py uses entity.py
ui.py uses grid.py and entity.py
```

## Data Flow
1. `Game.run()` starts and creates initial level via `map_generator.py`
2. `InputHandler` captures W/A/S/D keys
3. Player movement triggers collision checks with monsters/treasures
4. `combat.py` resolves any monster encounters
5. `ui.py` renders the current state
6. Level progression when player reaches DOOR tile
