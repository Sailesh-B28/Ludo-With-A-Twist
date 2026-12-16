import Special_Spaces

class Board:
    """
    This Board Class represents the GUI component of the game, where
    it manages token positions, special spaces, captures, and board display.
    """
    def __init__(self, layout_file="special_spaces.txt", player=None, computer=None):
        """
        This constructor initializes the Board object.

        Args:
            layout_file(str): Filename of the special spaces text file, where each row in this file is in the format: space_number, special_space_class_name
            player(Player): When str is called on this Player object, it will return their token symbol
            computer(Computer): When str is called on this Computer object, it will return their token symbol
        """
        self.board_size = Special_Spaces.LAST_FINISH_SPACE # Total Spaces
        self.player=player
        self.computer=computer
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

        if space in self.special_tiles:
            return self.special_tiles[space].is_safe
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
        tile = None
        if target in self.special_tiles:
            tile=self.special_tiles[target] # this will used for check for special tile
        tile=self.special_tiles.get(target) # this will used for check for special tile
        if tile is not None:
            final_pos, is_safe, skip_turn = tile.move(target)
            return (final_pos,True,is_safe,skip_turn)

        #If it's a normal tile...
        return (target,True, False, False)

    def _build_move_dict(self, player_id, actions, description)->dict:
        """
        This method is a helper method for get_possible_moves(), which is used in Player.py and Computer.py.

        Args:
            player_id(str): current player key ("player" or "computer")
            actions(list): list of (token_id, steps) tuples for the move.
            description(str): Human-readable label shown in the player's menu

        
        Returns:
            dict: It contains the following keys:  "description", "actions", "destination", "is_winning",
                  "captures", "is_safe", "risk", and "skip_turn".
        """
        opp="computer" if player_id=="player" else "player"
        opp_positions= list(self.positions[opp]) # copies oppenent positions
        my_positions=list(self.positions[player_id]) # copies current player positions

        captures= False
        is_safe_landing= False
        is_winning= False
        risk= False
        skip_turn= False
        last_destination= 0

        # Simulate each step in the move plan
        for token_id, steps in actions:
            desination,is_valid,safe,skip=self._simulate_single_step(my_positions[token_id],steps)
            my_positions[token_id]=desination
            last_destination=desination

            if safe:
                is_safe_landing= True
            if skip:
                skip_turn= True

            # Checking if move  captures an oppenent token
            if 1<=desination<self.board_size and not safe and desination in opp_positions:
                captures=True
                # It checks each of the opponent's two tokens, and if one is sitting on destination, it sets that token's position back to 0 (Home Base).
                for i in range(len(opp_positions)):
                    if opp_positions[i]==desination:
                        opp_positions[i]=0

        # Checking if both tokens reached space 30
        if my_positions[0]==self.board_size and my_positions[1]==self.board_size:
            is_winning= True

        # Checking if any token ends 1..6 spaces ahead of an opponent (capture risk)
        for pos in my_positions:
            if 1 <= pos < self.board_size and not self.is_safe_space(pos):
                for opp_pos in opp_positions:
                    if 1 <= opp_pos < pos and (pos - opp_pos) <= 6:
                        risk = True

        return {
            "description": description,
            "actions": actions,
            "destination": last_destination,
            "resulting_positions": my_positions,
            "is_winning": is_winning,
            "captures": captures,
            "is_safe": is_safe_landing,
            "risk": risk,
            "skip_turn": skip_turn,
        }

    def get_possible_moves(self,player_id,dice)->list:
        """
        This method generates all legal Combine and Split move options for a dice roll

        Args:
            player_id(str): current player key ("player" or "computer"
            dice(list): 2 integers representing the dice rolled.

        Returns:
            list: Valid move dictionaries (through _build_move_dict), or an empty list if no legal moves exist.
        """
        positions= self.positions[player_id]
        d1,d2=dice
        moves=[]

        # Option 1: Combine both dice onto 1 token
        combined=d1+d2
        for token_id in (0,1):
            destination, valid,is_safe,skip_turn = self._simulate_single_step(positions[token_id], combined)
            if valid:
                description=f"Combine ({d1}+{d2}={combined}) on Token {token_id + 1}"
                moves.append(self._build_move_dict(player_id,[(token_id,combined)],description))

        # Option 2: Split dice across 2 seperate tokens
        seen= set() # ensures that the player doesn't see the exact same move listed twice in their menu
        for first_die, second_die in [(d1,d2),(d2,d1)]:
            for t1 in (0,1): # where t1 is token 1
                destination1,valid1,is_safe1,skip1=self._simulate_single_step(positions[t1],first_die)
                if not valid1: # skips if the first token can't legally move first_die
                    continue

                has_second=False # used for tracking if the second die can be used
                for t2 in (0,1):
                    if t1==t2:
                        continue
                    destination2,valid2,is_safe2,skip2=self._simulate_single_step(positions[t2],second_die)
                    if valid2: # if both tokens can move
                        has_second=True
                        pair= sorted([f"{t1}:{first_die}", f"{t2}:{second_die}"])  # Sort both token moves
                        signature=f"{pair[0]},{pair[1]}"  # Combine into a single string ID
                        if signature not in seen: # only adds to seen if this exact split doesn't exist in the set.
                            seen.add(signature)
                            description=f"Split: Token {t1 + 1} moves {first_die}, Token {t2 + 1} moves {second_die}"
                            moves.append(self._build_move_dict(player_id, [(t1, first_die), (t2, second_die)], description))
               
                # Allow moving just 1 token if the second die has no legal move
                if not has_second: 
                    signature=f"{t1}:{first_die}" # Create single-action string ID
                    if signature not in seen:
                        seen.add(signature)
                        description=f"Move Token {t1 + 1} by {first_die} (second die {second_die} unusable)"
                        moves.append(self._build_move_dict(player_id, [(t1, first_die)], description))

        return moves # returns all legal move dictionaries

    def apply_move(self, player_id, move)->bool:
        """
        This method executes the chosen move on the board and resolves any captures.

        Args:
            player_id(str): current player key ("player" or "computer"
            move(dict or None): Selected move dictionary from get_possible_moves()
        
        Returns:
            bool: Returns True if the player landed on Skip_Turn and skips their next turn, else False.
        """
        if not move: # if a move is not available
            return False

        opp = "computer" if player_id == "player" else "player"
        skip_next=False # Tracks whether player skips their next turn

        for token_id, steps in move["actions"]:
            curr=self.positions[player_id][token_id] #token's current space
            new_pos, valid, is_safe, skip_turn = self._simulate_single_step(curr, steps)
            if not valid:
                continue

            self.positions[player_id][token_id]=new_pos
            print(f"{player_id.capitalize()} Token {token_id + 1}: {curr} -> {new_pos}")

            if skip_turn: # token lands on a Skip_turn space..
                skip_next=True
                print(f"* {player_id.capitalize()} landed on Skip_Turn and will skip next turn!")

            # Announce when a token lands on a Catapult or Obstacle
            if curr != 0:
                target = min(self.board_size, curr + steps)
                tile = self.special_tiles.get(target)

                if isinstance(tile, Special_Spaces.Catapault):
                    print(f"* {player_id.capitalize()} Token {token_id + 1} landed on a Catapult at space {target}!")
                    print(f"* Token moved forward to space {new_pos}.")

                elif isinstance(tile, Special_Spaces.Obstecle):
                    print(f"* {player_id.capitalize()} Token {token_id + 1} landed on an Obstacle at space {target}!")
                    print(f"* Token moved backward to space {new_pos}.")
     


            # Checking for opponent capture if token landed on an active, non-safe space
            if 1 <= new_pos < self.board_size and not is_safe:
                for opp_token_id in range(len(self.positions[opp])):
                    if self.positions[opp][opp_token_id] == new_pos:
                        self.positions[opp][opp_token_id] = 0 # sent the captured token back to home base
                        print(f"* CAPTURED! {opp.capitalize()} Token {opp_token_id + 1} sent back to 0!")


        return skip_next

    def GUI_board(self, snake=False):
        """
        This method creates the GUI for this game.

        Returns:
            None: It will print the board with 30 spaces and the home base token count.
        """
        if snake:
            self.snake_board()
            return
        
        player_home=0
        for p in self.positions["player"]:
            if p == 0:
                player_home+=1

        computer_home=0
        for c in self.positions["computer"]:
            if c == 0:
                computer_home+=1

        print("\n" + "-" * 40)
        print("Home Base:")
        print(f"\t{self.player}: [{player_home}]")
        print(f"\t{self.computer}: [{computer_home}]")
        print("-" * 40)

        for space in range(1, self.board_size + 1):
            tokens = []

            player_tokens= [f"{self.player}{i + 1}" for i in range(len(self.positions["player"])) if self.positions["player"][i] == space] # checking if player tokens are at this space
            computer_tokens= [f"{self.computer}{i + 1}" for i in range(len(self.positions["computer"])) if self.positions["computer"][i] == space] # checking if computer tokens are at this space

            tokens=player_tokens+computer_tokens # Combining both player and computer tokens at this space

            special_labels=""
            if space==self.board_size:
                special_labels=" [FINISH/END]"
            elif space in self.special_tiles:
                tile=self.special_tiles[space]
                if isinstance(tile,Special_Spaces.Catapault):
                    special_labels=" [CATAPAULT]"
                elif isinstance(tile,Special_Spaces.Obstecle):
                    special_labels=" [OBSTECLE]"
                elif isinstance(tile,Special_Spaces.Safety_Space):
                    special_labels=" [SAFE SPACE]"
                elif isinstance(tile,Special_Spaces.Skip_Turn):
                    special_labels=" [SKIP]"

            print(f"{space}: {tokens}{special_labels}")
        print("-" * 40)

    def snake_board(self, columns=6):
        """
        Displays the board in a snake-shaped layout with
        token positions and abbreviated special spaces.

        """

        print("\n" + "=" * 77)
        print("LUDO WITH A TWIST")
        print("Home Base:")
        print(f"{self.player}: {self.positions['player'].count(0)}")
        print(f"{self.computer}: {self.positions['computer'].count(0)}")
        print("=" * 77)

        cells = []

        for space in range(1, self.board_size + 1):
            tokens = []

            # Find the player tokens on this space
            for i in range(len(self.positions["player"])):
                if self.positions["player"][i] == space:
                    tokens.append(f"[{self.player}{i + 1}]")

            # Find the computer tokens on this space
            for i in range(len(self.positions["computer"])):
                if self.positions["computer"][i] == space:
                    tokens.append(f"[{self.computer}{i + 1}]")

            label = ""
            tile = self.special_tiles.get(space)

            # Abbreviate the special spaces
            if space == self.board_size:
                label = "END"
            elif isinstance(tile, Special_Spaces.Catapault):
                label = "CAT"
            elif isinstance(tile, Special_Spaces.Obstecle):
                label = "OBS"
            elif isinstance(tile, Special_Spaces.Safety_Space):
                label = "SAFE"
            elif isinstance(tile, Special_Spaces.Skip_Turn):
                label = "SKIP"

            cell = f"{space} {label} {' '.join(tokens)}"
            cells.append(cell.strip())

        # Separate the spaces into rows
        rows = [cells[i:i + columns]
                for i in range(0, len(cells), columns)]

        cell_width = max(18, max(len(cell) for cell in cells))

        # Reverse every other row to create a snake shape
        for i in range(len(rows)):
            row = rows[i] if i % 2 == 0 else rows[i][::-1]

            print("-" * (columns * 28 + 1))
            print("|" + "|".join(f"{cell:^27}" for cell in row) + "|")

        print("-" * (columns * 28 + 1))

        # Explain the special space abbreviations
        print("CAT = Catapult (+4 spaces)")
        print("OBS = Obstacle (-4 spaces)")
        print("SAFE = Safe Space")
        print("SKIP = Skip Next Turn")
        print("END = Finish")
        