class Board:
    def __init__(self):
        self.board_size = 30
        self.positions = {
            "p": [0,0],
            "c": [0,0]
        }
    def player_location(self):
        return self.positions["p"]

    def computer_location(self):
        return self.positions["c"]

    def GUI_board(self):
        for space in range(1, self.board_size + 1):
            tokens = []

            for i in range(2):
                if self.positions["p"][i] == space:
                    tokens.append(f"P{i + 1}")

                if self.positions["c"][i] == space:
                    tokens.append(f"C{i + 1}")

            print(space, tokens)
