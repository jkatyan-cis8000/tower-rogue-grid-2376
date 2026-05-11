"""UI module for rendering and displaying stats."""

import os
import sys


class UI:
    """User interface for rendering the game and displaying stats."""

    def __init__(self):
        self._has_color = sys.stdout.isatty()
        self._last_messages = []

    def clear_screen(self) -> None:
        """Clear the terminal screen using ANSI escape or os.system."""
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')

    def _color(self, code: str) -> str:
        """Return colored string if colors are available."""
        if self._has_color:
            return f'\033[{code}m'
        return ''

    def _color_reset(self) -> str:
        """Return color reset code."""
        if self._has_color:
            return '\033[0m'
        return ''

    def _get_monster_color(self) -> str:
        """Get monster color (red)."""
        return self._color('31')

    def _get_player_color(self) -> str:
        """Get player color (green)."""
        return self._color('32')

    def _get_door_color(self) -> str:
        """Get door color (yellow)."""
        return self._color('33')

    def _should_show_start(self, map_grid, player_x, player_y) -> bool:
        """Check if player is at start position."""
        if 0 <= player_x < len(map_grid) and 0 <= player_y < len(map_grid[0]):
            return map_grid[player_x][player_y] == 'S'
        return False

    def render_game(self, map_grid, player, monsters, chests) -> None:
        """Render the entire game with entities on top of the map."""
        output = []
        
        for y in range(len(map_grid[0]) if map_grid else 0):
            row = []
            for x in range(len(map_grid) if map_grid else 0):
                symbol = ' '
                
                if 0 <= x < len(map_grid) and 0 <= y < len(map_grid[0]):
                    tile = map_grid[x][y]
                    if tile == '#':
                        symbol = '#'
                    elif tile == '.':
                        symbol = '.'
                    elif tile == 'D':
                        symbol = 'D'
                    elif tile == 'S':
                        symbol = 'S'
                
                if 0 <= x < len(map_grid) and 0 <= y < len(map_grid[0]):
                    tile = map_grid[x][y]
                    if tile == 'D':
                        symbol = self._get_door_color() + 'D' + self._color_reset()
                    elif tile == 'S' and not (player.x == x and player.y == y):
                        symbol = 'S'
                    elif player.x == x and player.y == y:
                        symbol = self._get_player_color() + '@' + self._color_reset()
                    else:
                        monster_found = False
                        for monster in monsters:
                            if monster.x == x and monster.y == y:
                                symbol = self._get_monster_color() + monster.symbol + self._color_reset()
                                monster_found = True
                                break
                        
                        if not monster_found:
                            for chest in chests:
                                if chest.x == x and chest.y == y:
                                    symbol = 'C'
                                    break
                            
                            if symbol == 'S':
                                symbol = ' '
                            elif symbol == 'D':
                                symbol = 'D'
                            elif symbol == '.':
                                symbol = '.'
                            elif symbol == '#':
                                symbol = '#'
                
                row.append(symbol)
            output.append(''.join(row))
        
        print('\n'.join(output))

    def display_stats(self, player) -> None:
        """Display player HP and max HP."""
        color = self._get_player_color()
        reset = self._color_reset()
        print(f'{color}HP: {player.current_hp}/{player.max_hp}{reset}')

    def display_messages(self, messages) -> None:
        """Display last 5 combat/log messages."""
        self._last_messages = messages[-5:] if messages else []
        for msg in self._last_messages:
            print(msg)
