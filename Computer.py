class Computer:
    """
    This Represents the computer player in the Ludo game.
    The Computer evaluates possible moves and chooses the move with the highest score. 
    The Board is responsible for applying the selected move.
    """
        
    FINISH_SPACE = 30

    def __init__(self, board, player_id="computer", token_symbol="C"):
        """
        This initializes the computer player.
        
        Args:
            board: The Board object used to retrieve possible moves.
            player_id: Identifier for the computer player.
            token_symbol: It represents the computer's token symbol
        """
        self.board = board
        self.player_id = player_id
        self.token_symbol = token_symbol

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
        This calculates how many spaces a token has left to reach the finish.
        
        Args:
            token_position: The token's current position.
        
        Returns:
            The number of spaces remaining.
        """
        return max(0, self.FINISH_SPACE - token_position)

    def evaluate_move(self, move):
        """
        This assigns a score to a possible move. Winning and capture moves receive higher scores.
        Progress, safety, and risk are also considered.
        
        Args:
            move: A dictionary describing a possible move.
        
        Returns:
            An integer representing the move's score.
         """
        score = 0

        # Winning should always be the computer's highest priority.
        if move.get("is_winning", False):
            score += 1000

        # Reward moves that capture an opponent's token.
        if move.get("captures", False):
            score += 100

        # Reward landing on a safe space.
        if move.get("is_safe", False):
            score += 30

        # Avoid moves that put the computer's token at risk.
        if move.get("risk", False):
            score -= 30

        # Avoid spaces that cause the computer to skip its next turn.
        if move.get("skip_turn", False):
            score -= 50

        # Evaluate the progress of both tokens after the move.
        resulting_positions = move.get("resulting_positions")

        if resulting_positions is not None:
            for position in resulting_positions:
                score += self.FINISH_SPACE - self.computer_steps_to_win(position)

        else:
            # Fallback for moves created before Board adds resulting_positions.
            destination = move.get("destination", 0)
            score += self.FINISH_SPACE - self.computer_steps_to_win(destination)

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

    def __str__(self):
        """
        This method return the computer's token Symbol
                
        Returns:
            str: returns the computer's token symbol
        """
        return self.token_symbol