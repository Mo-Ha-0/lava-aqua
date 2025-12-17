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

def a_star(initial_state: GameState,
                 max_expansions: int = 500_000,
                 time_limit_s: Optional[float] = 120.0,
                 progress_every: int = 5000) -> Optional[List[Action]]:

    if initial_state.is_goal():
        return []

    start_time = time.time()
    
    g_cost = 0
    h_cost = heuristic(initial_state)
    f_cost = g_cost + h_cost
    
    frontier = [(f_cost, 0, initial_state)]
    counter = 1
    
    g_costs = {initial_state: g_cost}
    
    parents = {}
    
    closed_set = set()

    expansions = 0

    while frontier:
        
        if time_space_constraints(max_expansions, time_limit_s, start_time, expansions):
            return None

        f, _, current_state = heapq.heappop(frontier)
        current_g = g_costs.get(current_state, None)
        if current_g is None:
            continue
        if f - heuristic(current_state) > current_g:
            continue
            
        closed_set.add(current_state)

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
            if child in closed_set:
                continue

            tentative_g_cost = g_costs[current_state] + 1

            if child not in g_costs or tentative_g_cost < g_costs[child]:
                g_costs[child] = tentative_g_cost
                parents[child] = (current_state, action)
                
                h_cost = heuristic(child)
                f_cost = tentative_g_cost + h_cost

                heapq.heappush(frontier, (f_cost, counter, child))
                counter += 1

    print("A*: no solution found.")
    return None