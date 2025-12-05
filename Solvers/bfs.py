import time
from collections import deque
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
        # if time_limit_s is not None and (time.time() - start_time) > time_limit_s:
        #     elapsed_time = time.time() - start_time
        #     print(f"BFS: Time limit exceeded ({elapsed_time:.2f}s > {time_limit_s}s)")
        #     return None
        # if expansions > max_expansions:
        #     print("BFS: Maximum expansions reached")
        #     return None

        state = frontier.popleft()
        expansions += 1

        if expansions % progress_every == 0:
            elapsed_time = time.time() - start_time
            print(f"BFS expansions: {expansions}  frontier_size: {len(frontier)}  visited: {len(visited)}  elapsed_time: {elapsed_time:.2f}s")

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
                path = reconstruct_path(parents, child)
                elapsed_time = time.time() - start_time
                print(f"BFS: goal found after {expansions} expansions, frontier_size: {len(frontier)}, visited: {len(visited)}, solution length {len(path)}, elapsed_time: {elapsed_time:.2f}s")
                return path

            visited.add(child)
            frontier.append(child)

    print("BFS: no solution found.")
    return None
