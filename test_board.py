from Board import Board
import Special_Spaces

"""This tests Board.py and Special_Spaces.py"""

def create_board():
    """Creates a new board for each test"""
    return Board()
    


def test_board_initialization():
    """Verify the initial board size and token positioning"""
    board = create_board()

    assert board.board_size == 30
    assert board.player_location() == [0, 0]
    assert board.computer_location() == [0, 0]


def test_load_special_tiles():
    """Verify that special tiles are loaded properly"""
    board = create_board()

    assert len(board.special_tiles) == 11
    assert isinstance(board.special_tiles[1], Special_Spaces.Safety_Space)
    assert isinstance(board.special_tiles[5], Special_Spaces.Catapault)
    assert isinstance(board.special_tiles[8], Special_Spaces.Obstecle)
    assert isinstance(board.special_tiles[12], Special_Spaces.Skip_Turn)


def test_token_locations():
    """Verify that both sides return their current token positions"""
    board = create_board()
    board.positions["player"] = [5, 10]
    board.positions["computer"] = [7, 15]

    assert board.player_location() == [5, 10]
    assert board.computer_location() == [7, 15]


def test_safe_spaces():
    """Verify that safe/ordinary spaces are identified correctly"""
    board = create_board()

    assert board.is_safe_space(0) is True
    assert board.is_safe_space(1) is True
    assert board.is_safe_space(10) is True
    assert board.is_safe_space(30) is True
    assert board.is_safe_space(3) is False


def test_leave_home():
    """Verify that a token needs six steps to leave home"""
    board = create_board()

    assert board._simulate_single_step(0, 6) == (1, True, True, False)
    assert board._simulate_single_step(0, 4) == (0, False, True, False)


def test_normal_movement():
    """Verify movement onto an regular space"""
    board = create_board()

    assert board._simulate_single_step(1, 2) == (3, True, False, False)


def test_catapult():
    """Verify that a catapult moves a token forward four spaces"""
    board = create_board()

    assert board._simulate_single_step(3, 2) == (9, True, False, False)


def test_obstacle():
    """Verify that an obstacle moves a token backward four spaces"""
    board = create_board()

    assert board._simulate_single_step(6, 2) == (4, True, False, False)


def test_skip_turn():
    """Verify that landing on a skip space causes a skipped turn"""
    board = create_board()

    assert board._simulate_single_step(10, 2) == (12, True, False, True)
    board.positions["player"] = [10, 0]
    move = {"actions": [(0, 2)]}

    assert board.apply_move("player", move) is True
    assert board.player_location() == [12, 0]


def test_finish_space():
    """Verify that movement stops at the finish/last space"""
    board = create_board()
    destination, valid, safe, skip = board._simulate_single_step(29, 6)

    assert destination == 30
    assert valid is True
    assert board._simulate_single_step(30, 2) == (30, False, True, False)


def test_no_possible_moves():
    """Verify that no moves are available for an unusable roll"""
    board = create_board()

    assert board.get_possible_moves("player", [1, 2]) == []
    
def test_combined_dice():
    """Verify that combined dice can bring a token out of home"""
    board = create_board()
    moves = board.get_possible_moves("player", [3, 3])

    assert len(moves) == 2
    assert moves[0]["actions"] == [(0, 6)]
    assert moves[1]["actions"] == [(1, 6)]
    assert moves[0]["destination"] == 1


def test_split_dice():
    """Verify that dice can be split between two tokens"""
    board = create_board()
    board.positions["player"] = [1, 2]
    moves = board.get_possible_moves("player", [2, 3])
    split_moves = [move for move in moves if move["actions"] == [(0, 2), (1, 3)]]

    assert len(split_moves) == 1
    assert split_moves[0]["resulting_positions"] == [3, 9]


def test_move_simulation_does_not_change_board():
    """Verify that move simulation does not change the board state"""
    board = create_board()
    board.positions["player"] = [1, 0]
    board.positions["computer"] = [3, 0]
    moves = board.get_possible_moves("player", [1, 1])

    assert any(move["captures"] for move in moves)
    assert board.player_location() == [1, 0]
    assert board.computer_location() == [3, 0]


def test_capture():
    """Verify that capturing a token sends it home"""
    board = create_board()
    board.positions["player"] = [1, 0]
    board.positions["computer"] = [3, 0]
    move = {"actions": [(0, 2)]}

    assert board.apply_move("player", move) is False
    assert board.player_location() == [3, 0]
    assert board.computer_location() == [0, 0]


def test_safe_space_prevents_capture():
    """Verify that safe spaces prevent captures"""
    board = create_board()
    board.positions["player"] = [9, 0]
    board.positions["computer"] = [10, 0]
    board.apply_move("player", {"actions": [(0, 1)]})

    assert board.player_location() == [10, 0]
    assert board.computer_location() == [10, 0]


def test_winning_move():
    """Verify that a winning move brings both tokens to the finish space"""
    board = create_board()
    board.positions["player"] = [30, 29]
    moves = board.get_possible_moves("player", [1, 2])

    assert moves[0]["is_winning"] is True
    board.apply_move("player", moves[0])
    assert board.player_location() == [30, 30]


def test_board_display():
    """Verify that displaying the board preserves token positions"""
    board = create_board()
    board.player = "P"
    board.computer = "C"
    board.positions["player"] = [3, 0]
    board.GUI_board()

    assert board.player_location() == [3, 0]
    assert board.computer_location() == [0, 0]
