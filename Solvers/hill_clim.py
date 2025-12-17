import time
import heapq
from typing import List, Optional, Tuple
from Game.actions import get_actions, apply_action
from Game.environment import update_environment
from Game.game_state import GameState
from Solvers.helpers import print_progress, print_win_message, time_space_constraints, reconstruct_path, Action

def manhattan_distance(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> int:
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def heuristic(state: GameState) -> int:
    cost = 0
    for i, row in enumerate(state.grid):
        for j, c in enumerate(row):
            if state.key_tiles[i][j]:
                cost += manhattan_distance(state.player_pos, (i, j)) + manhattan_distance((i, j), state.goal_pos)
            if state.lava_tiles[i][j]:
                cost += 5
    cost += manhattan_distance(state.player_pos, state.goal_pos)
    return cost * 100

def hill_clim(initial_state: GameState,
           max_expansions: int = 500_000,
           time_limit_s: Optional[float] = 120.0,
           progress_every: int = 5000) -> Optional[List[Action]]:

    if initial_state.is_goal():
        return []

    start_time = time.time()

    counter = 0
    start_h = heuristic(initial_state)
    frontier = [(start_h, counter, initial_state)]
    counter += 1

    parents = {initial_state: None}

    best_h = {initial_state: start_h}

    expansions = 0

    while frontier:
        if time_space_constraints(max_expansions, time_limit_s, start_time, expansions):
            return None

        h, _, current_state = heapq.heappop(frontier)

        if best_h.get(current_state, None) is not None and h > best_h[current_state]:
            continue

        expansions += 1

        print_progress(expansions, frontier, start_time, progress_every, __name__.split('.')[-1].upper())

        if current_state.is_goal():
            return print_win_message(expansions, frontier, start_time, current_state, parents, __name__.split('.')[-1].upper())

        for action in get_actions(current_state):
            child = apply_action(current_state, action)
            if child is None:
                continue
            child = update_environment(child)

            if child.is_lost():
                continue

            h_child = heuristic(child)

            if child not in best_h or h_child < best_h[child]:
                best_h[child] = h_child
                parents[child] = (current_state, action)
                heapq.heappush(frontier, (h_child, counter, child))
                counter += 1

    print("Hill_climbng: no solution found.")
    return None