from game import TicTacToe
from bot import Bot

class Match:
    def __init__(self):
        self.game = TicTacToe()
        self.player_mark = None
        self.opponent_mark = None
        self.bot = Bot()
        self.bot.import_data()

    def player_move(self):
        while True:
            try:
                position = int(input("Enter your move (1-9): ")) - 1
            except ValueError:
                print("Invalid input. Try again.")
                continue
            if position in self.game.available_moves():
                self.game.place_marker(position, self.player_mark)
                break
            else:
                print("Invalid move. Try again.")

    def match(self):
        input_mark = input("Choose your mark (X/O): ").upper()
        while input_mark not in ["X", "O"]:
            print("Invalid mark. Try again.")
            input_mark = input("Choose your mark (X/O): ").upper()
                
        self.player_mark = input_mark
        self.opponent_mark = "O" if input_mark == "X" else "X"

        self.game.print_board()

        if self.player_mark == "X":
            position = self.bot.choose_move(self.game, self.opponent_mark)
            self.game.place_marker(position, self.opponent_mark)
            self.game.print_board()


        while True:
            self.player_move()
            self.game.print_board()
            if self.game.check_winner(self.player_mark):
                print("You win!")
                break
            elif not self.game.available_moves():
                print("It's a tie!")
                break
            
            position = self.bot.choose_move(self.game, self.opponent_mark)
            self.game.place_marker(position, self.opponent_mark)
            self.game.print_board()

            if self.game.check_winner(self.opponent_mark):
                print("Opponent wins!")
                break
            elif not self.game.available_moves():
                print("It's a tie!")
                break
        
if __name__ == "__main__":
    match = Match()
    match.match()