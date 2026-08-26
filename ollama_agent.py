import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "tictactoe"

def board_to_text(board):
    cells = []

    for i, cell in enumerate(board):
        if cell == " ":
            cells.append(str(i + 1))
        else:
            cells.append(cell)

    return (
        f"{cells[0]} | {cells[1]} | {cells[2]}\n"
        f"{cells[3]} | {cells[4]} | {cells[5]}\n"
        f"{cells[6]} | {cells[7]} | {cells[8]}"
    )

import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "tictactoe"

# MOVE_SCHEMA = {
#     "type": "object",
#     "properties": {
#         "move": {
#             "type": "integer",
#             "enum": [1, 2, 3, 4, 5, 6, 7, 8, 9]
#         }
#     },
#     "required": ["move"]
# }


def board_to_text(board):
    cells = []

    for i, cell in enumerate(board):
        if cell == " ":
            cells.append(str(i + 1))
        else:
            cells.append(cell)

    return (
        f"{cells[0]} | {cells[1]} | {cells[2]}\n"
        f"{cells[3]} | {cells[4]} | {cells[5]}\n"
        f"{cells[6]} | {cells[7]} | {cells[8]}"
    )

def choose_move(game):

    board = board_to_text(game.board)
    legal = game.legal_moves()

    # Only allow currently legal moves.
    move_schema = {
        "type": "object",
        "properties": {
            "move": {
                "type": "integer",
                "enum": legal
            }
        },
        "required": ["move"]
    }

    prompt = f"""
You are playing Tic-Tac-Toe as X.

Board:

{board}

Available moves:

{legal}

Choose one available move.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "format": move_schema,
            "stream": False
        }
    )

    result = response.json()["response"]

    try:
        data = json.loads(result)
        move = data["move"]
    except (json.JSONDecodeError, KeyError, TypeError):
        print("Invalid AI response:", repr(result))
        return None

    return move