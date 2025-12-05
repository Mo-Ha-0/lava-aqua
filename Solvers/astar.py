import time
import heapq
from typing import List, Optional, Tuple

from Game.actions import get_actions, apply_action
from Game.environment import update_environment
from Game.game_state import GameState

Action = Tuple[int, int]


def reconstruct_path(parents: dict, goal_state: GameState) -> List[Action]:
    path = []
    cur = goal_state
    while True:
        entry = parents.get(cur)
        if entry is None:
            break
        parent_state, action = entry
        path.append(action)
        cur = parent_state
    path.reverse()
    return path


def manhattan_distance(pos1: Tuple[int, int], pos2: Tuple[int, int]) -> int:
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])


def heuristic(state: GameState) -> int:
    return manhattan_distance(state.player_pos, state.goal_pos)


def a_star(initial_state: GameState,
                 max_expansions: int = 200_000,
                 time_limit_s: Optional[float] = 30.0,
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
        # if time_limit_s is not None and (time.time() - start_time) > time_limit_s:
        #     elapsed_time = time.time() - start_time
        #     print(f"A*: Time limit exceeded ({elapsed_time:.2f}s > {time_limit_s}s)")
        #     return None
        # if expansions > max_expansions:
        #     print("A*: Maximum expansions reached")
        #     return None

        f, _, current_state = heapq.heappop(frontier)
        current_g = g_costs.get(current_state, None)
        if current_g is None:
            continue
        if f - heuristic(current_state) > current_g:
            continue
            
        closed_set.add(current_state)

        expansions += 1

        if expansions % progress_every == 0:
            elapsed_time = time.time() - start_time
            print(f"A* expansions: {expansions}  frontier_size: {len(frontier)}  closed_set: {len(closed_set)}  elapsed_time: {elapsed_time:.2f}s")

        if current_state.is_goal():
            path = reconstruct_path(parents, current_state)
            elapsed_time = time.time() - start_time
            print(f"A*: goal found after {expansions} expansions, frontier_size: {len(frontier)}, closed_set: {len(closed_set)}, solution length {len(path)}, elapsed_time: {elapsed_time:.2f}s")
            return path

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