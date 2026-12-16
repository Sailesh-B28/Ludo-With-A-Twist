import pytest
from Player import Player
from Board import Board


def test_player_init():
    """
    Verify whether __int__() sets default and custom player attributes.
    """
    board = Board()
    default_player = Player(board)
    assert default_player.board is board
    assert default_player.player_id == "player"
    assert default_player.token_symbol == "P"
    assert default_player.FINISH_SPACE == 30

    custom_player=Player(board,"Player123","A")
    assert custom_player.player_id == "Player123"
    assert custom_player.token_symbol == "A"

def test_player_str():
    """
    Verify whether __str__() returns the player's current token symbol.
    """
    board = Board()
    default_player = Player(board)
    assert str(default_player) == "P"

    custom_player=Player(board,"Player123","A")
    assert str(custom_player) == "A"

def  test_player_steps_to_win():
    """
    Verify whether player_steps_to_win() calculates remaining distance and doesn't go below 0.
    """
    board = Board()
    default_player = Player(board)

    assert default_player.player_steps_to_win(0) == 30
    assert default_player.player_steps_to_win(18) == 12
    assert default_player.player_steps_to_win(30) == 0
    assert default_player.player_steps_to_win(35) == 0


def test_player_turn_no_moves():
    """
    Verify whether player_turn() returns None when no legal moves exist.
    """
    board = Board()
    custom_player=Player(board,"player","A")
    assert custom_player.player_turn([2,3]) is None

    


