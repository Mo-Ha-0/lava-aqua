import sys
import warnings
from Solvers.hill_clim import hill_clim
from Solvers.bfs import bfs
from Solvers.dfs import dfs
from Solvers.ucs import ucs
from Solvers.astar import a_star
warnings.filterwarnings("ignore")
from Game.environment import update_environment
import pygame
from Game.game_state import GameState
from Game.level_loader import load_level_from_text
from Game.actions import ( ACTION_NAMES, UP, DOWN, LEFT, RIGHT, apply_action )
from Game.scene import ( draw_grid, draw_game_over_screen, TILE_SIZE, FPS, select_level_screen, load_real_textures )

def reset_game(level_text: str):
    grid, numbers, player_pos, goal_pos, lava_tiles, aqua_tiles, key_tiles = load_level_from_text(level_text)
    return GameState(grid, numbers, player_pos, goal_pos, lava_tiles, aqua_tiles, key_tiles)

def run_game(level_text: str):
    print(level_text)
    if not pygame.get_init():
        pygame.init()
    print("pygame window initializing...")
    initial_level_text = level_text
    state = reset_game(level_text)
    # print('state.grid: ', state.grid)
    # print('state.numbers: ', state.numbers)
    # print('state.player_pos: ', state.player_pos)
    # print('state.lava_tiles: ', state.lava_tiles)
    # print('state.aqua_tiles: ', state.aqua_tiles)
    # print('state.key_tiles: ', state.key_tiles)
    rows, cols = len(state.grid), len(state.grid[0])
    screen = pygame.display.set_mode((cols*TILE_SIZE, rows*TILE_SIZE))
    textures = load_real_textures(TILE_SIZE)


    clock = pygame.time.Clock()
    button_width = 180
    button_height = 60
    button_spacing = 20
    total_buttons_width = button_width * 2 + button_spacing
    buttons_start_x = (cols * TILE_SIZE - total_buttons_width) // 2
    button_y = (rows * TILE_SIZE) // 2 + 40
    restart_button_rect = pygame.Rect(buttons_start_x, button_y, button_width, button_height)
    quit_button_rect = pygame.Rect(buttons_start_x + button_width + button_spacing, button_y, button_width, button_height)
    
    keep_going_brother = True    
    should_exit = False
    temp_state = list()
    temp_state.append(state)
    game_won = False
    game_lost = False
    while keep_going_brother:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                keep_going_brother = False
                should_exit = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if game_won or game_lost:
                    if restart_button_rect.collidepoint(event.pos):
                        state = reset_game(initial_level_text)
                        temp_state.clear()
                        temp_state.append(state)
                        game_won = False
                        game_lost = False
                        print("Game restarted!")
                    elif quit_button_rect.collidepoint(event.pos):
                        keep_going_brother = False
                        should_exit = True
                        print("Game quit!")
            elif event.type == pygame.KEYDOWN:
                if not game_won and not game_lost:
                    action = None
                    if event.key == pygame.K_UP:
                        action = UP
                    elif event.key == pygame.K_DOWN:
                        action = DOWN
                    elif event.key == pygame.K_LEFT:
                        action = LEFT
                    elif event.key == pygame.K_RIGHT:
                        action = RIGHT
                    elif event.key == pygame.K_q:
                        keep_going_brother = False
                        should_exit = True
                    elif event.key == pygame.K_p:
                        keep_going_brother = False
                        main()
                    elif event.key == pygame.K_r:
                        state = reset_game(initial_level_text)
                        temp_state.clear()
                        temp_state.append(state)
                    elif event.key == pygame.K_z:
                        if len(temp_state) > 1:
                            state = temp_state[len(temp_state) - 1]
                            temp_state.pop()
                    elif event.key == pygame.K_b:
                        print("Running BFS...")
                        solution = bfs(state)

                        if solution:
                            readable = [ACTION_NAMES[a] for a in solution]
                            print("Solution found:", " → ".join(readable))
                            print("Solution length: ", len(readable))
                            for action in solution:
                                pygame.time.delay(150)
                                new_state = apply_action(state, action)
                                if new_state:
                                    new_state = update_environment(new_state)
                                    state = new_state
                                    pygame.display.flip()
                                    draw_grid(screen, state, textures)
                                    if state.is_goal():
                                        game_won = True
                                        print("WIN! Goal reached!")
                                        break
                            print("BFS finished path execution.")
                        else:
                            print("No solution found.")
                    elif event.key == pygame.K_d:
                        print("Running DFS...")
                        solution = dfs(state)

                        if solution:
                            readable = [ACTION_NAMES[a] for a in solution]
                            print("Solution found:", " → ".join(readable))
                            print("Solution length: ", len(readable))
                            for action in solution:
                                pygame.time.delay(150)
                                new_state = apply_action(state, action)
                                if new_state:
                                    new_state = update_environment(new_state)
                                    state = new_state
                                    draw_grid(screen, state, textures)
                                    pygame.display.flip()
                                    if state.is_goal():
                                        game_won = True
                                        print("WIN! Goal reached!")
                                        break
                            print("DFS finished path execution.")
                        else:
                            print("No solution found.")
                    elif event.key == pygame.K_u:
                        print("Running UCS...")
                        solution = ucs(state)

                        if solution:
                            readable = [ACTION_NAMES[a] for a in solution]
                            print("Solution found:", " → ".join(readable))
                            print("Solution length: ", len(readable))
                            for action in solution:
                                pygame.time.delay(150)
                                new_state = apply_action(state, action)
                                if new_state:
                                    new_state = update_environment(new_state)
                                    state = new_state
                                    draw_grid(screen, state, textures)
                                    pygame.display.flip()
                                    if state.is_goal():
                                        game_won = True
                                        print("WIN! Goal reached!")
                                        break
                            print("UCS finished path execution.")
                            
                    elif event.key == pygame.K_h:
                        print("Running Hill_Clim...")
                        solution = hill_clim(state)

                        if solution:
                            readable = [ACTION_NAMES[a] for a in solution]
                            print("Solution found:", " → ".join(readable))
                            print("Solution length: ", len(readable))
                            for action in solution:
                                pygame.time.delay(150)
                                new_state = apply_action(state, action)
                                if new_state:
                                    new_state = update_environment(new_state)
                                    state = new_state
                                    draw_grid(screen, state, textures)
                                    pygame.display.flip()
                                    if state.is_goal():
                                        game_won = True
                                        print("WIN! Goal reached!")
                                        break
                            print("Hill_Clim finished path execution.")
                        else:
                            print("No solution found.")
                    elif event.key == pygame.K_a:
                        print("Running A*...")
                        solution = a_star(state)

                        if solution:
                            readable = [ACTION_NAMES[a] for a in solution]
                            print("Solution found:", " → ".join(readable))
                            print("Solution length: ", len(readable))
                            for action in solution:
                                pygame.time.delay(150)
                                new_state = apply_action(state, action)
                                if new_state:
                                    new_state = update_environment(new_state)
                                    state = new_state
                                    draw_grid(screen, state, textures)
                                    pygame.display.flip()
                                    if state.is_goal():
                                        game_won = True
                                        print("WIN! Goal reached!")
                                        break
                            print("A* finished path execution.")
                        else:
                            print("No solution found.")
                    if action is not None and not (game_won or game_lost):
                        new_state = apply_action(state, action)
                        if new_state is not None:
                            temp_state.append(state)
                            new_state = update_environment(new_state)
                            state = new_state
                            print(f"Player moved to: {state.player_pos}")
                            if state.is_goal():
                                game_won = True
                                print("WIN! Goal reached!")
                            if state.is_lost():
                                game_lost = True
                                print("LOSE! Player stepped into lava!")
                        else:
                            print("Invalid move!")
                elif (game_won or game_lost):
                    if event.key == pygame.K_r:
                        state = reset_game(initial_level_text)
                        temp_state.clear()
                        temp_state.append(state)
                        game_won = False
                        game_lost = False
                        print("Game restarted!")
                    elif event.key == pygame.K_q:
                        keep_going_brother = False
                        should_exit = True
                    elif event.key == pygame.K_p:
                        keep_going_brother = False
                        should_exit = True
                        main()
        screen.fill((0, 0, 0))
        draw_grid(screen, state, textures)
        if game_won:
            draw_game_over_screen(screen, cols * TILE_SIZE, rows * TILE_SIZE, True, restart_button_rect, quit_button_rect)
        elif game_lost:
            draw_game_over_screen(screen, cols * TILE_SIZE, rows * TILE_SIZE, False, restart_button_rect, quit_button_rect)
        pygame.display.flip()
        clock.tick(FPS)
    return should_exit


def main():
    filename = sys.argv[1] if len(sys.argv) > 1 else None
    pygame.init()
    try:
        if filename:
            with open(f"Levels/{filename}") as f:
                level_text = f.read()
            run_game(level_text)
        else:
            while True:
                level_path = select_level_screen()
                if not level_path:
                    break
                with open(level_path) as f:
                    level_text = f.read()
                should_exit = run_game(level_text)
                if should_exit:
                    break
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()
