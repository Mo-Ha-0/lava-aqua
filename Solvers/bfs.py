import time
from collections import deque
from typing import List, Optional, Tuple
from Game.actions import get_actions, apply_action
from Game.environment import update_environment
from Game.game_state import GameState
from Solvers.helpers import print_progress, print_win_message, time_space_constraints, reconstruct_path, Action


def bfs(initial_state: GameState,
                       max_expansions: int = 200_000,
                       time_limit_s: Optional[float] = 30.0,
                       progress_every: int = 5000) -> Optional[List[Action]]:
    if initial_state.is_goal():
        return []

    start_time = time.time()
    frontier = deque([initial_state])
    parents = {}
    visited = set([initial_state])

    expansions = 0

    while frontier:
        
        # if time_space_constraints(500_000, 30.0, start_time, expansions):
        #     return None

        state = frontier.popleft()
        expansions += 1

        print_progress(expansions, frontier, len(visited), start_time, progress_every, __name__.split('.')[-1].upper())

        for action in get_actions(state):
            child = apply_action(state, action)
            if child is None:
                continue
            child = update_environment(child)

            if child.is_lost():
                continue
            if child in visited:
                continue

            parents[child] = (state, action)

            if child.is_goal():
                return print_win_message(expansions, frontier, start_time, child, parents, __name__.split('.')[-1].upper())

            visited.add(child)
            frontier.append(child)

    print("BFS: no solution found.")
    return None
