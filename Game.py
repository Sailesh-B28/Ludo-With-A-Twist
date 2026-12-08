import random
from Board import Board
from Player import Player
from Computer import Computer


class Game:
    """This represents the main controller of the game, including managing dice,
    player and computer turns, win conditions, and game statistics"""
    
    def __init__(self, output_file="game_stats.txt"):
        """Initialize the game
        
        Args:
            output_file: the file used to store game results    
        """
        # store the name of the stats file
        self.output_file = output_file

        # create the board object
        self.board_object = Board()

        # create the player and computer using the same board
        self.player_object = Player(self.board_object, player_id="p")
        self.computer_object = Computer(self.board_object, player_id="c")
        
    def roll_dice(self):
        """This rolls two six-sided dice
        
        Returns:
            a list containing the two dice values
        """
        # generate two random integers(int) between 1 and 6
        dice1 = random.randint(1, 6)
        dice2 = random.randint(1, 6)

        return [dice1, dice2]
    
    def write_to_file(self, text: str):
        """This writes the result of a game to the output file

        Args:
            text: the result of the completed game.

        Returns:
            None
        """
        # open the file in append mode to keep previous results
        with open(self.output_file, "a") as file:
            file.write(f"{text}\n")
    
    def game_stats(self):
        """"""