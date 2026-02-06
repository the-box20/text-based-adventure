import pytest
from adventure import AdventureGame, CommandError, GameState
from word import world


def test_movement():
    game = AdventureGame(world)
    game.handle_command("go north")
    assert game.player.location == "kitchen"


def test_take_item():
    game = AdventureGame(world)
    game.handle_command("go north")
    game.handle_command("take key")
    assert "key" in game.player.inventory


def test_invalid_direction():
    game = AdventureGame(world)
    with pytest.raises(CommandError):
        game.handle_command("go west")


def test_win_condition():
    game = AdventureGame(world)
    game.handle_command("go north")
    game.handle_command("go east")
    assert game.state == GameState.WON
