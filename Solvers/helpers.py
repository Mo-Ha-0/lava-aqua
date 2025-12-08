import string
from Game.game_state import GameState
from typing import List, Tuple
import time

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

def time_space_constraints(max_expansions: int = 500_000,
                time_limit_s: float = 30.0,
                start_time: float = time.time(),
                expansions: int = None) -> None:
    if time_limit_s is not None and (time.time() - start_time) > time_limit_s:
        elapsed_time = time.time() - start_time
        print(f"BFS: Time limit exceeded ({elapsed_time:.2f}s > {time_limit_s}s)")
        return True
    if expansions > max_expansions:
        print("BFS: Maximum expansions reached")
        return True
    return False

def print_progress(expansions: int,
                   frontier: List,
                   generated: int,
                   start_time: float,
                   progress: int = 5000,
                   algorithm: string = None) -> None:
    if expansions % progress == 0:
        elapsed = time.time() - start_time
        print(f"{algorithm} expansions: {expansions}, frontier: {len(frontier)}, generated: {generated}, elapsed: {elapsed:.2f}s!")

def print_win_message(expansions: int,
                      frontier: List,
                      start_time: float,
                      state: GameState,
                      parents: dict,
                      algorithm: string) -> None:
    path = reconstruct_path(parents, state)
    elapsed = time.time() - start_time
    print(f"{algorithm}: goal found after {expansions} expansions,"
            f" frontier {len(frontier)},"
            f" solution length {len(path)}, elapsed {elapsed:.2f}s")
    return path