from adventure import Room, World

world = World(
    start_room="hall",
    win_room="treasure",
    rooms={
        "hall": Room(
            name="hall",
            description="You are in a dark hall.",
            exits={"north": "kitchen"},
        ),
        "kitchen": Room(
            name="kitchen",
            description="A dirty kitchen.",
            exits={"south": "hall", "east": "treasure"},
            items=["key"],
        ),
        "treasure": Room(
            name="treasure",
            description="You found the treasure! 💰",
            exits={},
        ),
    },
)
