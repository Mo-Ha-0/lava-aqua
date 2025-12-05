import time
import heapq
from typing import List, Tuple
from Game.actions import apply_action, get_actions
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

def ucs(initial_state: GameState,
        progress: int = 5000,
        max_expansions: int = 500_000,
        time_limit_s: float = 30.0) -> List[Action] | None:

    if initial_state.is_goal():
        return []

    start_time = time.time()

    frontier = []
    counter = 0
    cntr = 0
    for i, row in enumerate(initial_state.grid):
        for j, c in enumerate(row):
            if initial_state.lava_tiles[i][j]:
                cntr += 1
    heapq.heappush(frontier, (cntr * 100, counter, initial_state))

    costs = {initial_state: cntr * 100}

    parents = {}

    expansions = 0
    generated = 1

    while frontier:

        # if time_limit_s and (time.time() - start_time) > time_limit_s:
        #     print("UCS: time limit exceeded")
        #     return None

        # if expansions > max_expansions:
        #     print("UCS: max expansions reached")
        #     return None

        cost, _, state = heapq.heappop(frontier)

        if state in costs and cost > costs[state]:
            continue

        expansions += 1

        if expansions % progress == 0:
            elapsed = time.time() - start_time
            print(f"UCS expansions: {expansions} frontier: {len(frontier)}"
                  f"generated: {generated} elapsed: {elapsed:.2f}s")

        if state.is_goal():
            path = reconstruct_path(parents, state)
            elapsed = time.time() - start_time
            print(f"UCS: goal found after {expansions} expansions,"
                  f" frontier {len(frontier)},"
                  f" solution length {len(path)}, elapsed {elapsed:.2f}s")
            return path

        for action in get_actions(state):
            child = apply_action(state, action)
            generated += 1

            if child is None:
                continue

            child = update_environment(child)

            if child.is_lost():
                continue

            cntr = 0
            for i, row in enumerate(child.grid):
                for j, c in enumerate(row):
                    if child.lava_tiles[i][j]:
                        cntr += 1
            new_cost = cost + 1 + (cntr * 100)

            if child not in costs or new_cost < costs[child]:
                costs[child] = new_cost
                parents[child] = (state, action)
                counter += 1
                heapq.heappush(frontier, (new_cost, counter, child))

    print(f"UCS: no solution found. generated: {generated}")
    return None
