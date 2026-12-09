import re

class Player:
    """This represents the human player in the Ludo game.
    
    The Player selects a token symbol and chooses from the possible moves
    provided by the Board"""
    
    # the final space that a token must reach to finish
    FINISH_SPACE = 30
    
    def __init__(self, board, player_id="player", token_symbol="P"):
        """This initializes the human player.
        
        Args:
            board: The Board object used to retrieve possible moves
            player_id: Identifier for the human player
            token_symbol: Symbol representing the player's tokens
        """
        self.board = board
        self.player_id = player_id
        self.token_symbol = token_symbol
        
    def player_symbol_selection(self):
        """This allows the player to select a token from their tokens
        
        Returns:
            a string (str) representing the player's token symbol
        """
        # continue asking til the player enters a valid symbol
        while True:
            symbol = input("Choose a letter for your token: ").strip().upper()
            
            # make sure symbol is single letter thats not C
            if re.fullmatch(r"[ABD-Z]", symbol):
                
                # update player's token symbol
                self.token_symbol = symbol
                
                # return selected symbol
                return self.token_symbol
            
            # telling the player that their input is invalid
            print("Please enter a single letter other than C")
            
    def player_steps_to_win(self, token_position):
        """This calculates how many spaces a token has left to reach the finish
        
        Args:
            token_position: the token's current position
            
        Returns:
            the number of spaces remaining (bool)
        """
        # subtract the token's position from the finish space
        return max(0, self.FINISH_SPACE - token_position)
    
    def player_turn(self, dice):
        """This lets the player select a possible move based on the dice rolled during their turn
        
        Args:
            dice: the dice values for the current turn
            
        Returns:
            the selected move, or None if no moves are available
        """
        # get all moves from Board based on dice and the current Player token positions
        possible_moves = self.board.get_possible_moves(self.player_id, dice)
        
        # display dice value
        print(f"\nYou rolled: {dice}")
        
        # check if player has any possible moves, if not, then end turn
        if not possible_moves:
            print("No possible moves. Your turn is over!")
            return None
        
        # display a list of available moves for the player
        print("\nAvailable moves:")
        
        # assign a number to each possible move, starting at 1
        for index in range(len(possible_moves)):
            move = possible_moves[index]
            print(f"{index + 1}. {move['description']}")
            
        # continue asking til player selects a move
        while True:
            try:
                # convert player's input into integer(int)
                selection = int(input("\nSelect a move: "))
                
                # check if the selected number is within the range of available moves
                if 1 <= selection <= len(possible_moves):
                    
                    # subtract 1 since lists start at index 0
                    selected_move = possible_moves[selection - 1]
                    
                    # confrim the player's selected move
                    print(f"You selected move {selected_move['description']}")
                    
                    # return move so Board can apply it
                    return selected_move
                
                print("Please select a valid move number")
            
            except ValueError:
                # handle input that can't be turned into integer(int)
                print("Please enter a number")
                
    def __str__(self):
        """This returns a string representing the player
        
        Returns:
            a string(str) containing the player's token symbol
        """
        return f"Player (Token: {self.token_symbol})"
        
        
        
        
                
