from Computer import Computer

class FakeBoard:
    """This is a temporary Board used to test the Computer class."""

    def __init__(self):
        self.received_player = None
        self.received_dice = None

    def get_possible_moves(self, player, dice):
        """This saves the player and dice values and return sample possible moves."""
        
        self.received_player = player
        self.received_dice = dice

        return [
            {
                "token_id": "C1",
                "current_position": 5,
                "destination": 9,
                "resulting_positions": [9, 10],
                "captures": False,
                "is_safe": False,
                "is_winning": False,
                "risk": False,
                "skip_turn": False
            },
            {
                "token_id": "C2",
                "current_position": 10,
                "destination": 16,
                "resulting_positions": [5, 16],
                "captures": True,
                "is_safe": True,
                "is_winning": False,
                "risk": False,
                "skip_turn": False
            },
            {
                "token_id": "C1",
                "current_position": 5,
                "destination": 7,
                "resulting_positions": [7, 10],
                "captures": False,
                "is_safe": False,
                "is_winning": False,
                "risk": True,
                "skip_turn": False
            },
            {
                "token_id": "C1",
                "current_position": 5,
                "destination": 8,
                "resulting_positions": [8, 10],
                "captures": False,
                "is_safe": False,
                "is_winning": False,
                "risk": False,
                "skip_turn": True
            }
        ]

def test_steps_to_win():
    """This checks that the computer calculates the remaining spaces to win."""
    
    board = FakeBoard()
    computer = Computer(board)

    assert computer.computer_steps_to_win(12) == 18
    assert computer.computer_steps_to_win(29) == 1
    assert computer.computer_steps_to_win(30) == 0

def test_evaluate_move():
    """This checks that a move gets the correct score based on its progress."""
    
    board = FakeBoard()
    computer = Computer(board)

    move = {
        "destination": 9,
        "resulting_positions": [9, 10],
        "captures": False,
        "is_safe": False,
        "is_winning": False,
        "risk": False,
        "skip_turn": False
    }

    assert computer.evaluate_move(move) == 19

def test_split_move_progress():
    """This checks that the computer scores progress when a move uses both dice."""
    
    board = FakeBoard()
    computer = Computer(board)

    split_move = {
        "destination": 14,
        "resulting_positions": [8, 14],
        "captures": False,
        "is_safe": False,
        "is_winning": False,
        "risk": False,
        "skip_turn": False
    }

    assert computer.evaluate_move(split_move) == 22

def test_winning_move_has_high_priority():
    """This checks that a winning move gets a higher score than a regular move."""
    
    board = FakeBoard()
    computer = Computer(board)

    winning_move = {
        "destination": 30,
        "resulting_positions": [30, 10],
        "is_winning": True
    }

    regular_move = {
        "destination": 29,
        "resulting_positions": [29, 10]
    }

    assert computer.evaluate_move(winning_move) > computer.evaluate_move(regular_move)

def test_fallback_progress_scoring():
    """This checks that the computer can score a move using its destination when no resulting positions are given."""
    
    board = FakeBoard()
    computer = Computer(board)

    move = {"destination": 12}

    assert computer.evaluate_move(move) == 12


def test_computer_possible_moves():
    """This checks that the computer gets possible moves using the correct player and dice values."""
    
    board = FakeBoard()
    computer = Computer(board)

    moves = computer.computer_possible_moves(6)

    assert len(moves) == 4
    assert board.received_player == "computer"
    assert board.received_dice == 6

def test_computer_move_logic():
    """This checks that the computer selects the expected move from the available options."""
    
    board = FakeBoard()
    computer = Computer(board)

    selected_move = computer.computer_move_logic(6)

    assert selected_move is not None
    assert selected_move["token_id"] == "C2"
    assert selected_move["destination"] == 16

def test_no_possible_moves():
    """This checks that the computer returns None when there are no possible moves."""
    
    board = FakeBoard()
    computer = Computer(board)

    assert computer.computer_token_selection([]) is None

def test_string_representation():
    """This checks that the computer's string representation is its token symbol."""
    
    board = FakeBoard()
    computer = Computer(board)

    assert str(computer) == "C"
