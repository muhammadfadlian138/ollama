from game import TicTacToe
from ollama_agent import choose_move as ai_move
from random_agent import choose_move as random_move

NUM_GAMES = 3

wins = 0
draws = 0
losses = 0

for game_number in range(1, NUM_GAMES + 1):

    game = TicTacToe()

    print(f"========== GAME {game_number} ==========")

    while not game.game_over():

        # AI plays X
        if game.current_player == "X":
            move = ai_move(game)

            if move is None:
                print("AI failed to make a valid move.")
                losses += 1
                break

            print(f"AI plays: {move}")

        # Random player plays O
        else:
            move = random_move(game)
            print(f"Random plays: {move}")

        game.make_move(move)
        game.display()

    else:
        winner = game.winner()

        if winner == "X":
            print("AI WINS!")
            wins += 1

        elif winner == "O":
            print("AI LOSES!")
            losses += 1

        else:
            print("DRAW!")
            draws += 1


print()
print("========== RESULTS ==========")
print("Wins:  ", wins)
print("Draws: ", draws)
print("Losses:", losses)