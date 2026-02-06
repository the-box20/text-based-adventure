from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional


# =========================
# Enums & Errors
# =========================

class GameState(Enum):
    IN_PROGRESS = "in_progress"
    WON = "won"
    LOST = "lost"


class CommandError(ValueError):
    pass


# =========================
# World Model
# =========================

@dataclass
class Room:
    name: str
    description: str
    exits: Dict[str, str]  # direction -> room_name
    items: List[str] = field(default_factory=list)


@dataclass
class World:
    rooms: Dict[str, Room]
    start_room: str
    win_room: Optional[str] = None


# =========================
# Player
# =========================

@dataclass
class Player:
    location: str
    inventory: List[str] = field(default_factory=list)


# =========================
# Engine
# =========================

class AdventureGame:
    """
    Pure game engine. No input() or print().
    """

    def __init__(self, world: World):
        if world.start_room not in world.rooms:
            raise ValueError("Start room does not exist")

        self.world = world
        self.player = Player(location=world.start_room)
        self.state = GameState.IN_PROGRESS

    def describe_location(self) -> str:
        room = self.world.rooms[self.player.location]
        lines = [room.description]

        if room.items:
            lines.append(f"You see: {', '.join(room.items)}")

        lines.append(f"Exits: {', '.join(room.exits.keys())}")
        return "\n".join(lines)

    def move(self, direction: str) -> str:
        room = self.world.rooms[self.player.location]

        if direction not in room.exits:
            raise CommandError("You can't go that way")

        self.player.location = room.exits[direction]

        if self.world.win_room and self.player.location == self.world.win_room:
            self.state = GameState.WON

        return self.describe_location()

    def take(self, item: str) -> str:
        room = self.world.rooms[self.player.location]

        if item not in room.items:
            raise CommandError("That item is not here")

        room.items.remove(item)
        self.player.inventory.append(item)
        return f"You picked up the {item}"

    def handle_command(self, command: str) -> str:
        parts = command.lower().split()

        if not parts:
            raise CommandError("Empty command")

        verb = parts[0]

        if verb == "look":
            return self.describe_location()

        if verb == "go" and len(parts) == 2:
            return self.move(parts[1])

        if verb == "take" and len(parts) == 2:
            return self.take(parts[1])

        if verb == "inventory":
            return (
                "Inventory: " + ", ".join(self.player.inventory)
                if self.player.inventory
                else "Inventory is empty"
            )

        raise CommandError("Unknown command")
