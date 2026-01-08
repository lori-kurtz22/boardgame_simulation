class Player:
    """Represents a player in the board game."""

    def __init__(self, name, index, start_position):
        """
        name: string
        index: (0=yellow, 1=black, 2=green, 3=blue)
        start_position: starting board position (int)
        """
        self.name = name
        self.index = index
        self.start_position = start_position
        self.position = start_position # current position, -1 means out
        self._strategy = None # function object implementing strategy
        self.win_count = 0 # number of matches won

    def set_strategy(self, strategy_function):
        """Assign a strategy function to this player."""
        self._strategy = strategy_function

    def get_strategy(self):
        """Return the strategy function for this player."""
        return self._strategy

    def reset_for_new_game(self):
        """Reset position for a new match."""
        self.position = self.start_position

    def is_out(self):
        """Return True if this player has been eliminated."""
        return self.position == -1

    def throw_out(self):
        """Eliminate this player from the game."""
        self.position = -1
