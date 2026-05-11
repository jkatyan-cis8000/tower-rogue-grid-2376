"""Combat module for combat resolution."""

import random
from dataclasses import dataclass
from typing import Optional

from entity import Monster, Player


@dataclass
class CombatResult:
    """Result of a combat resolution."""
    damage_dealt: int
    monster_dead: bool
    player_dead: bool
    message: str


def damage_formula(player: Player, monster: Monster) -> int:
    """Calculate damage dealt by player to monster.
    
    Returns random damage between 10-20.
    """
    return random.randint(10, 20)


def resolve_combat(player: Player, monster: Monster) -> CombatResult:
    """Resolve combat between player and monster.
    
    Both parties deal damage simultaneously.
    Player damage is 10-20 random.
    Monster damage is monster.damage random.
    
    Returns CombatResult with damage dealt, and whether either party is dead.
    """
    monster_damage = monster.damage
    player_damage = damage_formula(player, monster)
    
    monster.hp -= player_damage
    player.current_hp -= monster_damage
    
    damage_dealt = player_damage
    
    if monster.hp <= 0:
        monster_dead = True
        message = f"You defeated the {monster.name} and dealt {damage_dealt} damage!"
    elif player.current_hp <= 0:
        player_dead = True
        message = f"The {monster.name} attacked you for {monster_damage} damage. You died!"
    else:
        player_dead = False
        monster_dead = False
        message = f"You dealt {damage_dealt} damage to the {monster.name}. It dealt {monster_damage} damage to you."
    
    return CombatResult(
        damage_dealt=damage_dealt,
        monster_dead=monster_dead,
        player_dead=player_dead,
        message=message
    )


def check_monster_collision(player: Player, monsters: list) -> Optional[Monster]:
    """Check if player position matches any monster position.
    
    Returns the monster if collision detected, None otherwise.
    """
    for monster in monsters:
        if monster.x == player.x and monster.y == player.y:
            return monster
    return None
