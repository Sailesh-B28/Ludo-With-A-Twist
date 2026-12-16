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
        self.player_object = Player(self.board_object, player_id="player")
        self.computer_object = Computer(self.board_object, player_id="computer")

        # So that Board.py can call Player's and Computer's __str__()
        self.board_object.player = self.player_object
        self.board_object.computer = self.computer_object
        
        # tracks if either side needs to skip their next turn
        self.player_skip_turn = False
        self.computer_skip_turn = False
        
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
        # title
        print("\nWelcome to Ludo (with a twist)!")
        input("Press Enter to start...")
        
        # player picks their their token symbol

        self.player_object.player_symbol_selection()
        
        # continue playing until someone wins
        while self.check_winner() is None:
            # display the board
            self.board_object.GUI_board(snake=True)
            
            ##### player turn #####
            print("\n --- Player's Turn! ---")
            
            # check if the player needs to skip their turn
            if self.player_skip_turn:
                print("Your turn is SKIPPED!")
                
                # reset so player can continue on the next turn
                self.player_skip_turn = False

            else:
                # wait for player to roll dice
                input("Press Enter Key To Roll The Dice ")
                dice = self.roll_dice()
                
                # let player select a possible move
                player_move = self.player_object.player_turn(dice)
                
                # apply the selected move (if you can)
                if player_move is not None:
                    
                # apply_move returns True if the player has to skip their next turn
                    self.player_skip_turn = self.board_object.apply_move("player", player_move)

            # check whether the player won before the computer moves
            if self.check_winner() is not None:
                break

            # display the updated board after the player's turn
            self.board_object.GUI_board(snake=True)
            
            ##### computer turn #####
            print("\n --- Computer's Turn! ---")

            # check whether the computer needs to skip its turn
            if self.computer_skip_turn:
                print("Computer's Turn is SKIPPED!")

                # reset so the computer can play its next turn
                self.computer_skip_turn = False

            else:
                # roll the dice for the computer
                dice = self.roll_dice()
                print(f"Computer rolled: {dice}")

                # allow the computer to select the best possible move
                computer_move = self.computer_object.computer_move_logic(dice)

                # check whether the computer has a possible move
                if computer_move is not None:

                    # display the move selected by the computer
                    print(f"Computer selected: {computer_move['description']}")

                    # apply the move and check for a skip-turn space
                    self.computer_skip_turn = self.board_object.apply_move("computer", computer_move)

                else:
                    print("The computer has no possible moves!")

            # check whether the computer won
            if self.check_winner() is not None:
                break

        ##### end of the game #####

        # display the final board
        self.board_object.GUI_board(snake=True)

        # determine the winner
        winner = self.check_winner()

        # announce the winner
        print(f"\n{winner.upper()} WINS!")

        # save the winner to the statistics file
        self.write_to_file(winner)

        # display the updated overall game statistics
        print(self.game_stats())
        


def main():
    """This creates and starts the Ludo game"""

    # create an instance of the Game class
    game = Game()

    # start the game
    game.play_game()


# only run main() when Game.py is executed directly
if __name__ == "__main__":
    main()
        