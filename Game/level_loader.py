def load_level_from_text(text: str):
    grid = []
    nums = []
    player_pos = None
    lava_tiles = []
    aqua_tiles = []
    key_tiles = []

    if text.count("P") != 1:
        raise Exception("Game must have exactly one start point")
    if text.count("G") != 1:
        raise Exception("Game must have exactly one goal")

    lines = [line.rstrip() for line in text.strip().splitlines()]

    for i, line in enumerate(lines):
        row = []
        num_row = []
        lava_row = []
        aqua_row = []
        kew_row = []
        split = line.split('-')
        for j, ch in enumerate(split):
            if len(ch) > 1 and not ch.isdigit():
                if ch == "KL":
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(True)
                    aqua_row.append(False)
                    kew_row.append(True)
                if ch == "KA":
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(False)
                    aqua_row.append(True)
                    kew_row.append(True)
            else:
                if ch == "P":
                    player_pos = (i, j)
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(False)
                    aqua_row.append(False)
                    kew_row.append(False)
                elif ch == "L":
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(True)
                    aqua_row.append(False)
                    kew_row.append(False)
                elif ch == "A":
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(False)
                    aqua_row.append(True)
                    kew_row.append(False)
                elif ch.isdigit():
                    row.append("0")
                    num_row.append(int(ch))
                    lava_row.append(False)
                    aqua_row.append(False)
                    kew_row.append(False)
                elif ch in ["B", "#", "R"]:
                    row.append(ch)
                    num_row.append(0)
                    lava_row.append(False)
                    aqua_row.append(False)
                    kew_row.append(False)
                elif ch in ["K"]:
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(False)
                    aqua_row.append(False)
                    kew_row.append(True)
                elif ch in ["G"]:
                    goal_pos = (i, j)
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(False)
                    aqua_row.append(False)
                    kew_row.append(False)
                else:
                    row.append("0")
                    num_row.append(0)
                    lava_row.append(False)
                    aqua_row.append(False)
                    kew_row.append(False)

        grid.append(tuple(row))
        nums.append(tuple(num_row))
        lava_tiles.append(tuple(lava_row))
        aqua_tiles.append(tuple(aqua_row))
        key_tiles.append(tuple(kew_row))

    return (
        tuple(grid),
        tuple(nums),
        player_pos,
        goal_pos,
        tuple(lava_tiles),
        tuple(aqua_tiles),
        tuple(key_tiles)
    )