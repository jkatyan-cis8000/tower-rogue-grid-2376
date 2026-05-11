"""Entity module for the roguelike game."""

import random


class Entity:
    """Base class for all entities in the game."""

    def __init__(self, x: int, y: int, symbol: str):
        self.x = x
        self.y = y
        self.symbol = symbol


class Player(Entity):
    """Player entity with health and movement capabilities."""

    def __init__(self, x: int, y: int):
        super().__init__(x, y, '@')
        self.max_hp = 100
        self.current_hp = 100

    def move(self, dx: int, dy: int, map) -> bool:
        """Attempt to move the player by dx, dy. Returns True if successful."""
        new_x = self.x + dx
        new_y = self.y + dy
        if map.is_passable(new_x, new_y):
            self.x = new_x
            self.y = new_y
            return True
        return False

    def heal(self, amount: int) -> None:
        """Increase HP by amount, capped at max_hp."""
        self.current_hp = min(self.current_hp + amount, self.max_hp)


class Monster(Entity):
    """Monster entity that can attack the player."""

    def __init__(self, name: str, x: int, y: int, difficulty: int = 1):
        self.name = name
        self.x = x
        self.y = y
        self.symbol = name[0].upper()
        self.hp = random.randint(30, 60) + (difficulty - 1) * 10
        self.damage = random.randint(5, 15) + (difficulty - 1) * 5

    def attack(self, player: Player) -> None:
        """Deal damage to the player's HP."""
        player.current_hp -= self.damage


class TreasureChest(Entity):
    """Treasure chest that can heal the player."""

    min_heal = 20
    max_heal = 30

    def __init__(self, x: int, y: int):
        super().__init__(x, y, '+')

    def use(self, player: Player) -> int:
        """Restore random HP between 20-30 and return the amount healed."""
        amount = random.randint(self.min_heal, self.max_heal)
        player.heal(amount)
        return amount
