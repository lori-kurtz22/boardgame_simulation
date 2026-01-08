import random
from player import Player

# Board constants
NUM_FIELDS = 52
SAFE_FIELDS = (1, 7, 14, 20, 27, 33, 40, 46)

# Helper functions for movement

def move_clockwise(position, value_rolled):
    """Return new position after a clockwise move."""
    return (position + value_rolled) % NUM_FIELDS

def move_counterclockwise(position, value_rolled):
    """Return new position after a counterclockwise move."""
    return (position - value_rolled) % NUM_FIELDS

# Strategy functions
# Parameters were kept the same for consistency even though not required for all functions

def cw_strategy(player_to_play_next, game_state, value_rolled):
    """Move clockwise."""
    return 0

def ccw_strategy(player_to_play_next, game_state, value_rolled):
    """Move counterclockwise."""
    return 1

def random_strategy(player_to_play_next, game_state, value_rolled):
    """Move randomly with probability 0.5 in each direction."""
    return random.randint(0, 1)

def eliminator_strategy(player_to_play_next, game_state, value_rolled):
    """
    If one direction knocks out an opponent, choose that direction.
    If both directions do or neither does, choose randomly.
    Return direction to move.
    """
    current_pos = game_state[player_to_play_next]

    # check what the two possible positions would be
    cw_pos = move_clockwise(current_pos, value_rolled)
    ccw_pos = move_counterclockwise(current_pos, value_rolled)

    cw_hit = False
    ccw_hit = False

    # check if there's an opponent in either of the two possible positions
    for idx, pos in enumerate(game_state):
        # ignore current player and players already out of the game
        if idx == player_to_play_next or pos == -1:
            continue

        if cw_pos == pos and cw_pos not in SAFE_FIELDS:
            cw_hit = True

        if ccw_pos == pos and ccw_pos not in SAFE_FIELDS:
            ccw_hit = True

    if cw_hit and not ccw_hit:
        return 0
    elif ccw_hit and not cw_hit:
        return 1
    else:
        return random.randint(0, 1)


# Core simulation

def count_active_players(players):
    """
    Return # of players still in game using generator expression and Player method
    """
    return sum(1 for p in players if not p.is_out())

def simulate_single_match(players):
    """
    Simulate a full game among the given players.
    Return the index of the winning player.
    """

    # Reset all players to starting state using Player method
    for p in players:
        p.reset_for_new_game()

    current_index = 0  # starting turn

    # Continue until only winning player is left
    while count_active_players(players) > 1: 
        player = players[current_index]

        # check if player is still in game using Player method
        if not player.is_out():
            # Roll dice
            roll = random.randint(1, 6)

            # Build current game state using generator expression and Player attribute
            game_state = tuple(p.position for p in players)

            # Get strategy function and choose direction using Player method
            strategy_function = player.get_strategy() 
            direction = strategy_function(player.index, game_state, roll) 

            # Calculate new position
            if direction == 0: 
                new_pos = move_clockwise(player.position, roll)
            else: 
                new_pos = move_counterclockwise(player.position, roll)

            # Check if someone gets thrown out
            if new_pos not in SAFE_FIELDS:
                for opp in players:
                    # confirm not current player or already out
                    if (opp.index != player.index and
                        not opp.is_out() and
                        opp.position == new_pos):
                        opp.throw_out()
                        break

            # Update player position attribute
            player.position = new_pos

        # Next player's turn, resets back to 0 after all players had their turn
        current_index = (current_index + 1) % len(players)

    # Determine winner
    for p in players:
        if not p.is_out():
            return p.index

def main():
    # Create players with name, index, and start_position
    yellow = Player("Yellow", 0, 4)
    black  = Player("Black",  1, 17)
    green  = Player("Green",  2, 30)
    blue   = Player("Blue",   3, 43)

    players = [yellow, black, green, blue]

    # Assign strategies using Player method
    yellow.set_strategy(cw_strategy)
    black.set_strategy(random_strategy)
    green.set_strategy(ccw_strategy)
    blue.set_strategy(eliminator_strategy)

    num_matches = 10000

    # run through simulations and update player win_count attribute if won
    for i in range(num_matches):
        winner_index = simulate_single_match(players)
        players[winner_index].win_count += 1

    # Collect statistics in order Yellow, Black, Green, Blue
    wins = [p.win_count for p in players]
    w1, w2, w3, w4 = wins
    percentages = [w / num_matches * 100 for w in wins]
    p1, p2, p3, p4 = percentages

    print(f"After simulating {num_matches} matches:")
    print("Winner Statistics (number of wins):")
    print(f"Yellow: {w1}, Black: {w2}, Green: {w3}, Blue: {w4}")
    print("Winner Statistics (win percentages):")
    print(f"Yellow: {p1:.2f}%, Black: {p2:.2f}%, Green: {p3:.2f}%, Blue: {p4:.2f}%")


if __name__ == "__main__":
    main()
