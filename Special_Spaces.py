from abc import ABC, abstractmethod

LAST_FINISH_SPACE=30 # This is the final winning space number 

class Special_Spaces(ABC):
    """
    The Special_Spaces Abstract Base Class represents a special tile on the 30-space track.
    """
    def __init__(self, location:int, token_movement: int = 0, is_safe: bool = False, skip_turn: bool = False):
        """
        This initializes Special_Spaces's object

        Args:
            location(int): The number where this tile sits
            token_movement(int): The number of spaces to move forward (+) or backword (-)
            is_safe(bool): Whether the token can be captured at this location
            skip_turn(bool): Whether the token skips next turn at this location
        """
        self.location = location
        self.token_movement = token_movement
        self.is_safe = is_safe
        self.skip_turn = skip_turn

    @abstractmethod
    def move(self, current_pos:int) -> tuple[int,bool,bool]:
        """
        This abstract method determines the tile location's effect when a token lands here.
        
        Args:
            current_pos(int): current token's position
        
        Returns:
            tuple[int,bool,bool]: This represents a tuple that has the following elements:
                                  token_movement, is_safe, skip_turn
        """
        pass

class Catapault(Special_Spaces):
    """
    This is a subclass of the Special_Spaces, which moves the token that lands in 
    this space +4 spaces forward
    """

    def __init__(self, location:int):
        """
        This intializes the Catapault's object, calls the super class's 
        __init__() method, and assigns token_movement=4, is_safe=Falase, and
        skip_turn=Falase.

        Args:
            location(int): The number where this tile sits
        
        """
        super().__init__(location, 4, False,  False)

    def move(self, current_pos:int) -> tuple[int,bool,bool]:
        """
        This method move the token from
        current location to 4 spaces forward
        
        Args:
            current_pos(int): current token's position
        
        Returns:
            tuple[int,bool,bool]: This represents a tuple that has the following elements:
                                  token_movement, is_safe, skip_turn
        """

        new_pos=min(LAST_FINISH_SPACE,current_pos+self.token_movement) # Cap at 30
        return (new_pos, self.is_safe,self.skip_turn)

class Obstecle(Special_Spaces):
    """
    This is a subclass of the Special_Spaces, which moves the token that lands in 
    this space -4 spaces backwards
    """

    def __init__(self, location:int):
        """
        This intializes the Obstecle's object, calls the super class's 
        __init__() method, and assigns token_movement=-4, is_safe=Falase, and
        skip_turn=Falase.

        Args:
            location(int): The number where this tile sits
        
        """
        super().__init__(location, -4, False,  False)

    def move(self, current_pos:int) -> tuple[int,bool,bool]:
        """
        This method move the token from
        current location to 4 spaces backward
        
        Args:
            current_pos(int): current token's position
        
        Returns:
            tuple[int,bool,bool]: This represents a tuple that has the following elements:
                                  token_movement, is_safe, skip_turn
        """

        new_pos=max(1,current_pos+self.token_movement) # Floor at 1
        return (new_pos, self.is_safe,self.skip_turn)

class Safety_Space(Special_Spaces):
    """
    This is a subclass of the Special_Spaces, which protects any token that lands
    in this space from being captured
    """
    
    def __init__(self, location:int):
        """
        This intializes the Obstecle's object, calls the super class's 
        __init__() method, and assigns token_movement=0, is_safe=True, and
        skip_turn=Falase.

        Args:
            location(int): The number where this tile sits
        
        """
        super().__init__(location, 0, True,  False)

    def move(self, current_pos:int) -> tuple[int,bool,bool]:
        """
        This method ensure that the token can't be captured.
        
        Args:
            current_pos(int): current token's position
        
        Returns:
            tuple[int,bool,bool]: This represents a tuple that has the following elements:
                                  token_movement, is_safe, skip_turn
        """

        return (current_pos, self.is_safe,self.skip_turn)

class Skip_Turn(Special_Spaces):
    """
    This is a subclass of the Special_Spaces, which causes the player or computer to lose their next turn
    """
    
    def __init__(self, location:int):
        """
        This intializes the Obstecle's object, calls the super class's 
        __init__() method, and assigns token_movement=0, is_safe=False, and
        skip_turn=True.

        Args:
            location(int): The number where this tile sits
        """
        super().__init__(location, 0, False,  True)

    def move(self, current_pos:int) -> tuple[int,bool,bool]:
        """
        This method makes the player/computer lose their next turn.
        
        Args:
            current_pos(int): current token's position
        
        Returns:
            tuple[int,bool,bool]: This represents a tuple that has the following elements:
                                  token_movement, is_safe, skip_turn
        """

        return (current_pos, self.is_safe,self.skip_turn)