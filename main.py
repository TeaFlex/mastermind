from mastermind import MasterMind, MasterMindException

if __name__ == "__main__":
    game = MasterMind(
        allow_duplicates=False,
        symbol_count=12,
        code_length=6,
        max_guess_attempts=3,
    )

    while True:

        game.clear_code()
        game.start_game()

        while not game.is_game_finished:
            try:
                guess_code = input(f"Make a guess ({game.guess_attempts_left} attempt(s) left): ")
                game.make_a_guess(guess_code=guess_code)
                correctly_placed, correctly_guessed = game.compare_last_attempt_code()
                print(f"Correctly placed: {correctly_placed}")
                print(f"Correctly guessed: {correctly_guessed}")
            except MasterMindException as e:
                print(e)

        if game.is_game_won:
            print(f"You won! The code was indeed {game.code}.")
        else:
            print(f"You lost... The code was {game.code}.")

        new_game_input = input("New game? (Y/n) > ").lower()
        
        if new_game_input not in ("yes", "y", "",):
            print("Exiting...")
            break
