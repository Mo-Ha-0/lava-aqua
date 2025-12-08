import time
import heapq
from typing import List, Tuple
from Game.actions import apply_action, get_actions
from Game.environment import update_environment
from Game.game_state import GameState
from Solvers.helpers import print_progress, print_win_message, time_space_constraints, reconstruct_path, Action

def calc_lava_cost(state: GameState):
    cntr = 0
    for i, row in enumerate(state.grid):
        for j, c in enumerate(row):
            if state.lava_tiles[i][j]:
                cntr += 1
    return cntr

def ucs(initial_state: GameState,
        progress: int = 5000,
        ) -> List[Action] | None:

    if initial_state.is_goal():
        return []

    start_time = time.time()
    expansions = 0
    generated = 1

    frontier = []
    counter = 0
    cntr = calc_lava_cost(initial_state)
    heapq.heappush(frontier, (cntr * 100, counter, initial_state))
    costs = {initial_state: cntr * 100}
    parents = {}

    while frontier:

        # if time_space_constraints(500_000, 30.0, start_time, expansions):
        #     return None

        cost, _, state = heapq.heappop(frontier)

        if state in costs and cost > costs[state]:
            continue

        expansions += 1

        print_progress(expansions, frontier, generated, start_time, progress, __name__.split('.')[-1].upper())

        if state.is_goal():
            return print_win_message(expansions, frontier, start_time, state, parents, __name__.split('.')[-1].upper())

        for action in get_actions(state):
            child = apply_action(state, action)
            generated += 1

            if child is None:
                continue

            child = update_environment(child)

            if child.is_lost():
                continue

            cntr = calc_lava_cost(child)

            new_cost = cost + 1 + (cntr * 100)

            if child not in costs or new_cost < costs[child]:
                costs[child] = new_cost
                parents[child] = (state, action)
                counter += 1
                heapq.heappush(frontier, (new_cost, counter, child))

    print(f"UCS: no solution found. generated: {generated}")
    return None
