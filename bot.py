import json
import random

from game import TicTacToe

class Bot:
    def __init__(self):
        self.data = {}

    # dane bota (import/export)
    def import_data(self):
        try:
            with open("bot_data.json", "r") as f:
                self.data = json.load(f)
        except FileNotFoundError:
            self.data = {}

    def export_data(self):
        with open("bot_data.json", "w") as f:
            json.dump(self.data, f)


    def learn(self):
        for i in range(100000):
            # partia
            game = TicTacToe()
            historyO = []
            historyX = []
            while True:
                # ruch O
                move = self.choose_move(game, "O", learning=True)
                game.place_marker(move, "O")
                historyO.append(game.board)
                if game.check_winner("O"):
                    self.update_data(historyO, historyX, "O")
                    break

                # remis
                if game.is_draw():
                    self.update_data(historyO, historyX, "draw")
                    break

                # ruch X
                move = self.choose_move(game, "X", learning=True)
                game.place_marker(move, "X")
                historyX.append(game.board)
                if game.check_winner("X"):
                    self.update_data(historyO, historyX, "X")
                    break

        self.export_data()

    def update_data(self, historyO, historyX, mode):
        match mode:
            case "O":
                for board in historyO:
                    x = self.data.get(board, 0.5)
                    self.data[board] = x + (1 - x) * 0.1
                for board in historyX:
                    x = self.data.get(board, 0.5)
                    self.data[board] = x + (0 - x) * 0.1
            case "X":
                for board in historyX:
                    x = self.data.get(board, 0.5)
                    self.data[board] = x + (1 - x) * 0.1
                for board in historyO:
                    x = self.data.get(board, 0.5)
                    self.data[board] = x + (0 - x) * 0.1
            case "draw":
                for board in historyO:
                    x = self.data.get(board, 0.5)
                    self.data[board] = x + (0.5 - x) * 0.1
                for board in historyX:
                    x = self.data.get(board, 0.5)
                    self.data[board] = x + (0.5 - x) * 0.1

    def choose_move(self, game, marker, learning=False):
        if learning:
            epsilon = 0.1
        else:
            epsilon = 0

        available_moves = game.available_moves()

        best_move_score = -1
        best_moves = []

        for move in available_moves:            
            new_board = game.board
            new_board = new_board[:move] + marker + new_board[move+1:]
            score = self.data.get(new_board, 0.5)
            if score > best_move_score:
                best_move_score = score
                best_moves = [move]
            elif score == best_move_score:
                best_moves.append(move)

        if learning and random.random() < epsilon:
            return random.choice(available_moves)
        return random.choice(best_moves)

if __name__ == "__main__":
    bot = Bot()
    bot.learn()