from adventure import AdventureGame, GameState, CommandError
from word import world

def main():
    game = AdventureGame(world)

    print("🗺️ Text Adventure Game")
    print(game.describe_location())

    while game.state == GameState.IN_PROGRESS:
        command = input("\n> ")

        try:
            response = game.handle_command(command)
            print(response)

        except CommandError as exc:
            print(f"❌ {exc}")

    if game.state == GameState.WON:
        print("\n🎉 You won!")


if __name__ == "__main__":
    main()
