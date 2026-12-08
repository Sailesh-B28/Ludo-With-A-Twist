import Special_Spaces

class Board:
    """
    This Board Class represents the GUI component of the game, where
    it manages token positions, special spaces, captures, and board display.
    """
    def __init__(self, layout_file="special_spaces.txt"):
        """
        This constructor initializes the Board object.

        Args:
            layout_file(str): Filename of the special spaces text file, where each row in this file is in the format: space_number, special_space_class_name
        
        """
        self.board_size = Special_Spaces.LAST_FINISH_SPACE # Total Spaces
        self.player_symbol="P" # It will be updated when Player chooses their symbol
        # Currently both the player and computer positions are at the Home Base
        self.positions = {
            "player": [0,0],
            "computer": [0,0]
        }
        self.special_tiles=self.load_special_tiles(layout_file)

    def load_special_tiles(self, layout_file)->dict:
        """
        This method reads the layout_file, and loads the data into tiles dictionary.

        Args:
            layout_file(str): Filename of the special spaces text file, each row in this file is in the format: space_number, special_space_class_name
        
        Returns:
            dict: This dictionary combines the space_number and special spaces class, which allows us to use the methods from Special_Spaces module
        """

        # Map the file labels to the Special_Spaces Subclasses
        tile_classes = ["Safety_Space", "Catapault", "Obstecle", "Skip_Turn"]
        tiles={}

        with open(layout_file,"r") as input_file: # reading each line of the layout_file
            for line in input_file:
                stripped_line=line.strip()
                if stripped_line=="": #if blank lines, skip
                    continue
                line_seperated = stripped_line.split(",")
                try:
                    space_num=int(line_seperated[0].strip()) # stores the space number from the line
                    special_tile_name=line_seperated[1].strip() # stores the special space tile type as a string
                    if special_tile_name in tile_classes:  # the Special_Spaces subclasses's object are being stored in the tiles dictionary
                        if special_tile_name=="Safety_Space":
                            tiles[space_num]=Special_Spaces.Safety_Space(space_num)
                        elif special_tile_name=="Catapault":
                             tiles[space_num]=Special_Spaces.Catapault(space_num)
                        elif special_tile_name=="Obstecle":
                             tiles[space_num]=Special_Spaces.Obstecle(space_num)
                        elif special_tile_name=="Skip_Turn":
                            tiles[space_num]=Special_Spaces.Skip_Turn(space_num)
                except ValueError:
                    print(f"Invalid lines in the {layout_file}, so unable to read")
        return tiles
    
    def player_location(self)->list:
        """
        This method returns the human player's current token positions.

        Returns:
            list: 2 intergers that represent the player's token spaces.
        """
        return self.positions["player"]

    def computer_location(self):
        """
        This method returns the human computer's current token positions.
        
        Returns:
            list: 2 intergers that represent the computer's token spaces.
        """
        return self.positions["computer"]

    def is_safe_space(self,space):
        """
        This method returns a boolean indicating whether this space protects tokens from being captured.

        Args:
            space(int): Board space number (0 to 30).
        
            Returns:
                bool: True if the space protects tokens from being captured, else False.
        """

        # if the space is the Home Base or Finish, then it is safe
        if space==0 or space==self.board_size:
            return True

        tile=self.special_tiles.move(space)
        if tile.is_safe==True:
            return True
        else:
            return False

    def _simulate_single_step(self,start_pos,steps) -> tuple[int,bool,bool,bool]:
        """
        This method tests a single token without changing the real board.

        Args:
            start_pos(int): Token's current space number
            step(int): number of spaces to move
        
        Returns:
            tuple[int,bool,bool,bool]: which contains the following elements: 
            final_pos, is_valid, is_safe, skip_turn
        """
        if start_pos==0: # where token is in Home Base
            if steps==6: # Needs a 6 (or combined 6) to enter space 1
                return (1,True,self.is_safe_space(1), False)
            return (0,False,True,False) # else don't move

        if start_pos==self.board_size: # Token reached space 30 (the End)
            return (self.board_size, False, True, False)

        target=min(self.board_size,start_pos+steps) # cap movement at 30
        tile=self.special_tiles[target] # this will used for check for special tile
        if tile is not None:
            final_pos, is_safe, skip_turn = tile.move(target)
            return (final_pos,True,is_safe,skip_turn)

        #If it's a normal tile...
        return (target,True, False, False)

    def GUI_board(self):
        for space in range(1, self.board_size + 1):
            tokens = []

            for i in range(2):
                if self.positions["p"][i] == space:
                    tokens.append(f"P{i + 1}")

                if self.positions["c"][i] == space:
                    tokens.append(f"C{i + 1}")

            print(space, tokens)
