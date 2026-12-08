from sandbox.prompts import prompt_int, prompt_text

STICK_PILE: int = 21


def main() -> None:
    sticks = STICK_PILE

    print("Welcome to 21 Sticks\n")
    vs_bot = prompt_int("1) Two players  2) Play against the bot: ", 1, 2) == 2
    player_1 = "Bot" if vs_bot else prompt_text("Player 1 - Enter your name: ")
    player_2 = prompt_text("Player 2 - Enter your name: ")
    players = [player_1, player_2]

    while sticks > 0:
        for index, player in enumerate(players):
            input_limit: int = 3 if sticks >= 3 else sticks

            if vs_bot and index == 0:
                sticks_taken = bot_move(sticks)
            else:
                sticks_taken = prompt_int(f"\n{player}, plesase take sticks (1-{input_limit}): ", 1, input_limit)
            sticks -= sticks_taken

            # breakout if win condition
            if sticks == 0:
                display_turn_message(player, sticks_taken, sticks, True)
                break

            display_turn_message(player, sticks_taken, sticks, False)


def display_turn_message(player_name: str, sticks_taken: int, sticks_remaining: int, win: bool) -> None:
    if win:
        print(f"{player_name} takes {sticks_taken}  -->  {player_name} wins!")
    else:
        print(f"{player_name} takes {sticks_taken}  -->  {sticks_remaining} sticks\n")


def bot_move(sticks: int) -> int:
    return 1 if sticks % 4 == 0 else sticks % 4


if __name__ == "__main__":
    main()
