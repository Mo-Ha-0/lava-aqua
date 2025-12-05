from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class GameState:
    grid: Tuple[Tuple[str, ...], ...]
    numbers: Tuple[Tuple[int, ...], ...]
    player_pos: Tuple[int, int]
    goal_pos: Tuple[int, int]
    lava_tiles: Tuple[Tuple[bool, ...], ...]
    aqua_tiles: Tuple[Tuple[bool, ...], ...]
    key_tiles: Tuple[Tuple[bool, ...], ...]

    # def hash(self):
    #     return hash((self.grid, self.numbers, self.player_pos, self.goal_pos, self.lava_tiles, self.aqua_tiles))

    # def eq(self, other):
    #     return (
    #         isinstance(other, GameState)
    #         and self.grid == other.grid
    #         and self.numbers == other.numbers
    #         and self.player_pos == other.player_pos
    #         and self.goal_pos == other.goal_pos
    #         and self.lava_tiles == other.lava_tiles
    #         and self.aqua_tiles == other.aqua_tiles
    #         and self.key_tiles == other.key_tiles
    #     )

    def is_keys_collected(self):
        for i, row in enumerate(self.grid):
            for j, c in enumerate(row):
                if self.key_tiles[i][j]:
                    return False
        return True

    def is_goal(self):
        if self.is_keys_collected():
            return self.player_pos == self.goal_pos

    def is_lost(self):
        i, j = self.player_pos

        return self.lava_tiles[i][j] or self.grid[i][j] == 'B'

