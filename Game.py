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
        """This calculates the total player and computer wins
        
        Returns:
            a string(str) containing the overal game stats
        """
        # initalize win counters
        player_wins = 0
        computer_wins = 0
        
        try:
            # open the file containing previous game results
            with open(self.output_file, "r") as file:
                # update counters
                for line in file:
                    result = line.strip()
                    
                    if result == "Player":
                        player_wins += 1
                    elif result == "Computer":
                        computer_wins += 1
                        
        except FileNotFoundError:
            pass

        # calculate the total number of completed games
        total_games = player_wins + computer_wins
        
        # return the formatted game stats
        return (
            f"\n *** GAME STATISTICS ***\n"
            f"Player Wins: {player_wins}\n"
            f"Computer Wins: {computer_wins}\n"
            f"Total Games Played: {total_games}\n"
            )
        
    def check_winner(self):
        """This checks whether the player or computer has won
        
        Returns:
            a string(str) identifying a winner, or None
        """
        # get positions current position of both sides' tokens
        player_positions = self.board_object.player_location()
        computer_positions = self.board_object.computer_location()
        
        # check whether both player tokens reached the finish
        if all(position == 30 for position in player_positions):
            return "Player"
        
        # check whether both computer tokens reached the finish
        if all(position == 30 for position in computer_positions):
            return "Computer"
        
        # if neither have won yet
        return None
    
    def play_game(self):
        """This manages the main game loop and alternate turns
        
        Returns:
            None
        """
        