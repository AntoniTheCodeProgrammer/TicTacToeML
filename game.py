class TicTacToe:
    def __init__(self):
        self.board = " " * 9

    def print_board(self):
        print("  BOARD")
        for i in range(3):
            print(self.board[i*3] + " | " + self.board[i*3+1] + " | " + self.board[i*3+2])

    def available_moves(self):
        moves = []
        for i in range(9):
            if self.board[i] == " ":
                moves.append(i)
        return moves

    def place_marker(self, index, marker):
        if self.board[index] == " ":
            self.board = self.board[:index] + marker + self.board[index+1:]
            return True
        return False

    def check_winner(self, marker):
        # Rzedy
        for i in range(3):
            if self.board[i*3] == self.board[i*3+1] == self.board[i*3+2] == marker:
                return True

        # Kolumny
        for col in range(3):
            if self.board[col] == self.board[3+col] == self.board[6+col] == marker:
                return True

        # Przekątne
        if self.board[0] == self.board[4] == self.board[8] == marker:
            return True
        return self.board[2] == self.board[4] == self.board[6] == marker

    def is_draw(self):
        return " " not in self.board and not self.check_winner("X") and not self.check_winner("O")