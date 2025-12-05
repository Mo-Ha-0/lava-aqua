from typing import List, Tuple, Optional
from .game_state import GameState


UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)

ALL_ACTIONS = [UP, DOWN, LEFT, RIGHT]

ACTION_NAMES = {
    UP: "UP",
    DOWN: "DOWN",
    LEFT: "LEFT",
    RIGHT: "RIGHT"
}

ACTIONS = [UP, DOWN, LEFT, RIGHT]

def is_valid_position(state: GameState, row: int, col: int) -> bool:

    return 0 <= row < len(state.grid) and 0 <= col < len(state.grid[0])


def is_wall(cell: str) -> bool:

    return cell in ['B', '#']

def is_number_not_zero(number: int) -> bool:
    return number != 0

def is_pushable_block(cell: str) -> bool:

    return cell == 'R'


def is_empty_or_water(state: GameState, row: int, col: int) -> bool:

    if not is_valid_position(state, row, col):
        return False
    
    cell = state.grid[row][col]

    return cell in ['0', 'G']


def is_empty_water_or_lava(state: GameState, row: int, col: int) -> bool:

    if not is_valid_position(state, row, col):
        return False
    
    cell = state.grid[row][col]
    if cell == 'G':
        return True

    if cell == '0':

        return True
    
    return False


def can_push_block(state: GameState, block_row: int, block_col: int, 
                   direction: Tuple[int, int]) -> bool:

    dr, dc = direction
    next_row = block_row + dr
    next_col = block_col + dc
    
    next_number = state.numbers[next_row][next_col]

    if not is_valid_position(state, next_row, next_col):
        return False
    
    if is_number_not_zero(next_number):
        return False
    
    return is_empty_water_or_lava(state, next_row, next_col)


def is_valid_action(state: GameState, action: Tuple[int, int]) -> bool:

    player_row, player_col = state.player_pos
    goal_row, goal_col = state.goal_pos
    dr, dc = action
    next_row = player_row + dr
    next_col = player_col + dc

    if not is_valid_position(state, next_row, next_col):
        return False
    
    next_cell = state.grid[next_row][next_col]
    next_number = state.numbers[next_row][next_col]
    
    if is_pushable_block(next_cell):
        return can_push_block(state, next_row, next_col, action)

    if is_number_not_zero(next_number):
        return False

    if next_row == goal_row and next_col == goal_col:
        return True

    if is_wall(next_cell):
        return False

    return True


def apply_action(state: GameState, action: Tuple[int, int]) -> Optional[GameState]:

    if not is_valid_action(state, action):
        return None
    
    player_row, player_col = state.player_pos
    dr, dc = action
    next_row = player_row + dr
    next_col = player_col + dc

    grid_list = [list(row) for row in state.grid]
    next_cell = grid_list[next_row][next_col]
    
    lava_list = [list(row) for row in state.lava_tiles]
    aqua_list = [list(row) for row in state.aqua_tiles]
    key_list = [list(row) for row in state.key_tiles]

    if key_list[next_row][next_col]:
        key_list[next_row][next_col] = False
    
    if is_pushable_block(next_cell):
        block_next_row = next_row + dr
        block_next_col = next_col + dc
        
        if lava_list[block_next_row][block_next_col]:
            lava_list[block_next_row][block_next_col] = False
        if aqua_list[block_next_row][block_next_col]:
            aqua_list[block_next_row][block_next_col] = False
        
        grid_list[block_next_row][block_next_col] = 'R'
    if grid_list[player_row][player_col] != 'G':
        grid_list[next_row][next_col] = '0'
        grid_list[player_row][player_col] = '0'

    if key_list[next_row][next_col]:
        key_list[next_row][next_col] = False
    
    new_player_pos = (next_row, next_col)
    
    new_grid = tuple(tuple(row) for row in grid_list)
    
    new_lava_tiles = tuple(tuple(row) for row in lava_list)
    new_aqua_tiles = tuple(tuple(row) for row in aqua_list)
    new_key_tiles = tuple(tuple(row) for row in key_list)
    
    new_state = GameState(
        grid=new_grid,
        numbers=state.numbers,
        player_pos=new_player_pos,
        goal_pos=state.goal_pos,
        lava_tiles=new_lava_tiles,
        aqua_tiles=new_aqua_tiles,
        key_tiles=new_key_tiles,
    )
    
    return new_state


def get_actions(state: GameState) -> List[Tuple[int, int]]:

    valid_actions = []
    for action in ALL_ACTIONS:
        if is_valid_action(state, action):
            valid_actions.append(action)
    return valid_actions
