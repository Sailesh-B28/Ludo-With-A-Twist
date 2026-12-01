class Computer:
    """
    This Represents the computer player in the Ludo game.

    The Computer evaluates possible moves and chooses the move
    with the highest score. The Board is responsible for
    applying the selected move.
    """

    FINISH_SPACE = 30

    def __init__(self, board, player_id="computer"):
        """
        This initializes the computer player.

        Args:
            board: The Board object used to retrieve possible moves.
            player_id: Identifier for the computer player.
        """
        self.board = board
        self.player_id = player_id

    def computer_possible_moves(self, dice):
        """
        This retrieves possible moves from the Board.

        Args:
            dice: The dice value or values for the current turn.

        Returns:
            A list of possible moves.
        """
        return self.board.get_possible_moves(self.player_id, dice)

    def computer_steps_to_win(self, token_position):
        """
        This calculates how many spaces a token has left to reach
        the finish.

        Args:
            token_position: The token's current position.

        Returns:
            The number of spaces remaining.
        """
        return max(0, self.FINISH_SPACE - token_position)

    def evaluate_move(self, move):
        """
        This assigns a score to a possible move.

        Winning and capture moves receive higher scores.
        Progress, safety, and risk are also considered.

        Args:
            move: A dictionary describing a possible move.

        Returns:
            An integer representing the move's score.
        """
        score = 0

        if move.get("is_winning", False):
            score += 1000

        if move.get("captures", False):
            score += 100

        if move.get("is_safe", False):
            score += 30

        if move.get("risk", False):
            score -= 30

        destination = move.get("destination", 0)
        steps_remaining = self.computer_steps_to_win(destination)
        score += self.FINISH_SPACE - steps_remaining

        return score

    def computer_token_selection(self, possible_moves):
        """
        This selects the move with the highest score.

        Args:
            possible_moves: A list of possible move dictionaries.

        Returns:
            The selected move, or None if no moves are available.
        """
        if not possible_moves:
            return None

        return max(possible_moves, key=self.evaluate_move)

    def computer_move_logic(self, dice):
        """
        This determines the computer's move for the current turn.

        Args:
            dice: The dice value or values for the current turn.

        Returns:
            The selected move, or None if no moves are available.
        """
        possible_moves = self.computer_possible_moves(dice)

        return self.computer_token_selection(possible_moves)
