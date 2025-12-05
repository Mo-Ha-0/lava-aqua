from typing import Tuple, Set
from .game_state import GameState

NEIGHBORS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def in_bounds(state: GameState, r: int, c: int) -> bool:
    return 0 <= r < len(state.grid) and 0 <= c < len(state.grid[0])


def update_environment(state: GameState) -> GameState:

    rows = len(state.grid)
    cols = len(state.grid[0])

    current_lava: Set[Tuple[int, int]] = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if state.lava_tiles[r][c]
    }
    current_aqua: Set[Tuple[int, int]] = {
        (r, c)
        for r in range(rows)
        for c in range(cols)
        if state.aqua_tiles[r][c]
    }

    def target_allowed(r: int, c: int) -> bool:
        if not in_bounds(state, r, c):
            return False

        if state.numbers[r][c] > 0:
            return False

        ch = state.grid[r][c]

        # if ch == 'G':
        #     return False

        if ch in ('R', 'B', 'S'):
            return False

        return True

    lava_targets: Set[Tuple[int, int]] = set()
    aqua_targets: Set[Tuple[int, int]] = set()

    for (r, c) in current_lava:
        for dr, dc in NEIGHBORS:
            nr, nc = r + dr, c + dc
            if target_allowed(nr, nc) and state.aqua_tiles[nr][nc] == False:
                lava_targets.add((nr, nc))

    for (r, c) in current_aqua:
        for dr, dc in NEIGHBORS:
            nr, nc = r + dr, c + dc
            if target_allowed(nr, nc):
                aqua_targets.add((nr, nc))

    blocks_created: Set[Tuple[int, int]] = set()

    for cell in aqua_targets:
        if cell in current_lava:
            blocks_created.add(cell)

    both_target_same = aqua_targets.intersection(lava_targets)
    for cell in both_target_same:
        blocks_created.add(cell)

    new_lava = set(current_lava).union(lava_targets)
    new_aqua = set(current_aqua).union(aqua_targets)

    for cell in blocks_created:
        if cell in new_lava:
            new_lava.discard(cell)
        if cell in new_aqua:
            new_aqua.discard(cell)

    new_grid_list = [list(row) for row in state.grid]

    for (r, c) in blocks_created:

        new_grid_list[r][c] = 'B'

    new_lava_tiles = tuple(
        tuple((r, c) in new_lava for c in range(cols))
        for r in range(rows)
    )
    new_aqua_tiles = tuple(
        tuple((r, c) in new_aqua for c in range(cols))
        for r in range(rows)
    )

    numbers_list = [list(row) for row in state.numbers]
    for i in range(len(numbers_list)):
        for j in range(len(numbers_list[i])):
            if numbers_list[i][j] > 0:
                numbers_list[i][j] -= 1

    new_numbers = tuple(tuple(row) for row in numbers_list)

    new_grid = tuple(tuple(row) for row in new_grid_list)

    return GameState(
        grid=new_grid,
        numbers=new_numbers,
        player_pos=state.player_pos,
        goal_pos=state.goal_pos,
        lava_tiles=new_lava_tiles,
        aqua_tiles=new_aqua_tiles,
        key_tiles=state.key_tiles
    )
