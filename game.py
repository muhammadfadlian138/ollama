class TicTacToe:
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [" "] * 9
        self.current_player = "X"
        return self.board

    def legal_moves(self):
        return [i + 1 for i, cell in enumerate(self.board) if cell == " "]

    def make_move(self, position):
        if position not in self.legal_moves():
            return False

        self.board[position - 1] = self.current_player
        self.current_player = "O" if self.current_player == "X" else "X"

        return True

    def winner(self):
        winning_lines = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6),
        ]

        for a, b, c in winning_lines:
            if (
                self.board[a] != " "
                and self.board[a] == self.board[b]
                and self.board[a] == self.board[c]
            ):
                return self.board[a]

        return None

    def is_draw(self):
        return self.winner() is None and len(self.legal_moves()) == 0

    def game_over(self):
        return self.winner() is not None or self.is_draw()

    def display(self):
        print()
        for row in range(3):
            cells = self.board[row * 3:(row + 1) * 3]

            print(
                f" {cells[0]} | {cells[1]} | {cells[2]} "
            )

            if row < 2:
                print("---+---+---")

        print()