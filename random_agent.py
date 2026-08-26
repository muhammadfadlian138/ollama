import random


def choose_move(game):
    return random.choice(game.legal_moves())