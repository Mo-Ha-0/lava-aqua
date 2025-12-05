import math
import os
import warnings
warnings.filterwarnings("ignore")
import pygame
from .game_state import GameState
from .level_loader import load_level_from_text

TILE_SIZE = 64
FPS = 144

COLORS = {
    "B": (60, 60, 60),
    "#": (120, 60, 0),
    "R": (139, 69, 19),
    "G": (255, 215, 0),
    "0": (220, 220, 220),
    "K": (128, 0, 128)
}

def get_level_files():
    base_dir = os.path.dirname(__file__)
    print(base_dir)
    base_dir = f"{base_dir}/../Levels"
    levels = []
    for entry in os.listdir(base_dir):
        if entry.startswith("lvl") and entry.endswith(".txt"):
            digits = "".join(ch for ch in entry if ch.isdigit())
            if not digits:
                continue
            level_number = int(digits)
            levels.append((level_number, entry, os.path.join(base_dir, entry)))
    levels.sort(key=lambda item: item[0])
    return levels


def select_level_screen():
    levels = get_level_files()
    width, height = 800, 600
    screen = pygame.display.set_mode((width, height))
    clock = pygame.time.Clock()
    title_font = pygame.font.SysFont("arial", 48, bold=True)
    level_font = pygame.font.SysFont("arial", 28, bold=True)
    info_font = pygame.font.SysFont("arial", 22)
    cols = max(1, min(4, math.ceil(math.sqrt(len(levels))))) if levels else 1
    button_width = 200
    button_height = 60
    spacing_x = 30
    spacing_y = 20
    total_width = cols * button_width + (cols - 1) * spacing_x
    start_x = (width - total_width) // 2
    rows = math.ceil(len(levels) / cols) if levels else 1
    total_height = rows * button_height + (rows - 1) * spacing_y
    start_y = max(150, (height - total_height) // 2)
    buttons = []
    for index, (level_number, level_name, level_path) in enumerate(levels):
        row = index // cols
        col = index % cols
        x = start_x + col * (button_width + spacing_x)
        y = start_y + row * (button_height + spacing_y)
        rect = pygame.Rect(x, y, button_width, button_height)
        buttons.append((rect, level_number, level_name, level_path))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_ESCAPE, pygame.K_q):
                return None
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for rect, level_number, level_name, level_path in buttons:
                    if rect.collidepoint(event.pos):
                        return level_path
        screen.fill((15, 20, 30))
        title_surface = title_font.render("Select Level", True, (255, 255, 255))
        title_rect = title_surface.get_rect(center=(width // 2, 80))
        screen.blit(title_surface, title_rect)
        if not levels:
            message_surface = info_font.render("No levels found", True, (200, 200, 200))
            message_rect = message_surface.get_rect(center=(width // 2, height // 2))
            screen.blit(message_surface, message_rect)
        else:
            mouse_pos = pygame.mouse.get_pos()
            for rect, level_number, level_name, level_path in buttons:
                hovered = rect.collidepoint(mouse_pos)
                base_color = (90, 140, 255) if hovered else (50, 50, 70)
                border_color = (255, 255, 255) if hovered else (100, 100, 130)
                pygame.draw.rect(screen, base_color, rect)
                pygame.draw.rect(screen, border_color, rect, 3)
                label = f"Level {level_number}"
                text_surface = level_font.render(label, True, (255, 255, 255))
                text_rect = text_surface.get_rect(center=rect.center)
                screen.blit(text_surface, text_rect)
        info_surface = info_font.render("Press ESC to quit", True, (200, 200, 200))
        info_rect = info_surface.get_rect(center=(width // 2, height - 40))
        screen.blit(info_surface, info_rect)
        pygame.display.flip()
        clock.tick(FPS)


def make_circular(surface):
    size = surface.get_size()
    mask = pygame.Surface(size, pygame.SRCALPHA)
    pygame.draw.circle(mask, (255, 255, 255, 255), (size[0]//2, size[1]//2), size[0]//2)
    result = pygame.Surface(size, pygame.SRCALPHA)
    result.blit(surface, (0, 0))
    result.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
    return result

def load_real_textures(tile_size):
    base_path = os.path.join(os.path.dirname(__file__), "../Assets")
    block = pygame.transform.scale(pygame.image.load(os.path.join(base_path, "Block.png")).convert(), (tile_size, tile_size))
    water = pygame.transform.scale(pygame.image.load(os.path.join(base_path, "Aqua.jpg")).convert_alpha(), (tile_size, tile_size))
    lava = pygame.transform.scale(pygame.image.load(os.path.join(base_path, "Lava.jpg")).convert_alpha(), (tile_size, tile_size))
    player = pygame.transform.scale(pygame.image.load(os.path.join(base_path, "Player.jpg")).convert_alpha(), (tile_size, tile_size))
    player = make_circular(player)

    goal = pygame.transform.scale(pygame.image.load(os.path.join(base_path, "Goal.png")).convert_alpha(), (tile_size, tile_size))
    rock = pygame.transform.scale(pygame.image.load(os.path.join(base_path, "Rock.png")).convert_alpha(), (tile_size, tile_size))

    return {"block": block, "water": water, "lava": lava, "player": player, "goal": goal, "rock": rock }

def draw_grid(screen, state: GameState, textures):
    textures = textures or {}
    font = pygame.font.SysFont("arial", 30, bold=True)
    font_hash = pygame.font.SysFont("arial", 48, bold=True)

    for i, row in enumerate(state.grid):
        for j, cell in enumerate(row):
            rect = pygame.Rect(j*TILE_SIZE, i*TILE_SIZE, TILE_SIZE, TILE_SIZE)
            
            if cell == "#":
                block_texture = textures.get("block")
                if not block_texture:
                    screen.blit(block_texture, rect)
                else:
                    base_color = COLORS.get("0", (220, 220, 220))
                    pygame.draw.rect(screen, base_color, rect)
                
                if state.aqua_tiles[i][j]:
                    water_texture = textures.get("water")
                    if water_texture:
                        screen.blit(water_texture, rect)
                    else:
                        water_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                        water_surface.set_alpha(128)
                        water_surface.fill((0, 50, 255))
                        screen.blit(water_surface, rect)
                
                if state.lava_tiles[i][j]:
                    lava_texture = textures.get("lava")
                    if lava_texture:
                        screen.blit(lava_texture, rect)
                    else:
                        lava_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                        lava_surface.fill((255, 0, 0))
                        screen.blit(lava_surface, rect)
                
                hash_text = font_hash.render("#", True, (60, 60, 60))
                hash_rect = hash_text.get_rect(center=(j*TILE_SIZE + TILE_SIZE//2, i*TILE_SIZE + TILE_SIZE//2))
                screen.blit(hash_text, hash_rect)
            else:
                block_texture = textures.get("block") if cell == "B" else None
                if block_texture:
                    screen.blit(block_texture, rect)
                else:
                    base_color = COLORS.get(cell, (200, 200, 200))
                    pygame.draw.rect(screen, base_color, rect)
                
                if cell in ["R"]:
                    rock_texture = textures.get("rock")
                    if rock_texture:
                        screen.blit(rock_texture, rect)
                    else:
                        rock_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                        rock_surface.fill((139, 69, 19))
                        screen.blit(rock_surface, rect)

                if cell in ["0"]:
                    if state.aqua_tiles[i][j]:
                        water_texture = textures.get("water")
                        if water_texture:
                            screen.blit(water_texture, rect)
                        else:
                            water_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                            water_surface.set_alpha(128)
                            water_surface.fill((0, 50, 255))
                            screen.blit(water_surface, rect)
                    if state.lava_tiles[i][j]:
                        lava_texture = textures.get("lava")
                        if lava_texture:
                            screen.blit(lava_texture, rect)
                        else:
                            lava_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                            lava_surface.set_alpha(128)
                            lava_surface.fill((255, 0, 0))
                            screen.blit(lava_surface, rect)
            
            pygame.draw.rect(screen, (0, 0, 0), rect, 1)

            num = state.numbers[i][j]
            if num > 0:
                block_texture = textures.get("block")
                if not block_texture:
                    screen.blit(block_texture, rect)
                else:
                    hash_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
                    hash_surface.fill((150, 220, 50))
                    screen.blit(hash_surface, rect)
                txt = font.render(str(num), True, (0, 0, 0))
                txt_rect = txt.get_rect(center=(j*TILE_SIZE + TILE_SIZE//2, i*TILE_SIZE + TILE_SIZE//2))
                screen.blit(txt, txt_rect)

    for i, row in enumerate(state.grid):
        for j, cell in enumerate(row):
            if state.key_tiles[i][j]:
                pygame.draw.circle(screen, COLORS.get("K", (128, 10, 128)), (j*TILE_SIZE+TILE_SIZE//2,i*TILE_SIZE+TILE_SIZE//2), TILE_SIZE//3)

    gxn, gyn = state.goal_pos
    gx, gy = state.goal_pos[1]*TILE_SIZE, state.goal_pos[0]*TILE_SIZE
    if state.grid[gxn][gyn] == 'R':
        rock_texture = textures.get("rock")
        if rock_texture:
            screen.blit(rock_texture, (gx, gy))
        else:
            rock_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
            rock_surface.fill((139, 69, 19))
            screen.blit(rock_surface, (gx, gy))
    else:
        goal_texture = textures.get("goal")
        no_goal_texture = textures.get("no_goal")
        if goal_texture:
            if not state.is_keys_collected() and no_goal_texture:
                screen.blit(no_goal_texture, (gx, gy))
            else:
                screen.blit(goal_texture, (gx, gy))
        else:
            goal_surface = pygame.Surface((TILE_SIZE, TILE_SIZE))
            goal_surface.set_alpha(128)
            goal_surface.fill((0, 255, 0))
            screen.blit(goal_surface, (gx, gy))

    px, py = state.player_pos[1]*TILE_SIZE, state.player_pos[0]*TILE_SIZE
    player_texture = textures.get("player")
    if player_texture:
        screen.blit(player_texture, (px, py))
    else:
        pygame.draw.circle(screen, (0, 255, 0), (px+TILE_SIZE//2, py+TILE_SIZE//2), TILE_SIZE//3)


def draw_game_over_screen(screen, width, height, is_win: bool, restart_button_rect, quit_button_rect):
    """
    Draw game over screen with message, restart button, and quit button.
    
    Args:
        screen: Pygame screen surface
        width: Screen width
        height: Screen height
        is_win: True if player won, False if lost
        restart_button_rect: Rectangle for the restart button
        quit_button_rect: Rectangle for the quit button
    """
    # Draw semi-transparent overlay
    overlay = pygame.Surface((width, height))
    overlay.set_alpha(200)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))
    
    # Draw message
    font_large = pygame.font.SysFont("arial", 48, bold=True)
    font_medium = pygame.font.SysFont("arial", 32, bold=True)
    
    if is_win:
        message = "YOU WIN!"
        color = (0, 255, 0)
    else:
        message = "GAME OVER!"
        color = (255, 0, 0)
    
    # Draw message text
    text_surface = font_large.render(message, True, color)
    text_rect = text_surface.get_rect(center=(width // 2, height // 2 - 80))
    screen.blit(text_surface, text_rect)
    
    # Draw instruction text
    font_small = pygame.font.SysFont("arial", 20)
    instruction_text = font_small.render("Press 'R' to restart, 'Q' to quit, or click buttons", True, (200, 200, 200))
    instruction_rect = instruction_text.get_rect(center=(width // 2, height // 2 - 20))
    screen.blit(instruction_text, instruction_rect)
    
    # Button colors
    restart_color = (100, 150, 255)
    restart_hover_color = (120, 170, 255)
    quit_color = (200, 100, 100)
    quit_hover_color = (220, 120, 120)
    
    # Check mouse position for hover effects
    mouse_pos = pygame.mouse.get_pos()
    
    # Draw restart button
    if restart_button_rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, restart_hover_color, restart_button_rect)
    else:
        pygame.draw.rect(screen, restart_color, restart_button_rect)
    pygame.draw.rect(screen, (255, 255, 255), restart_button_rect, 3)
    restart_text = font_medium.render("RESTART", True, (255, 255, 255))
    restart_text_rect = restart_text.get_rect(center=restart_button_rect.center)
    screen.blit(restart_text, restart_text_rect)
    
    # Draw quit button
    if quit_button_rect.collidepoint(mouse_pos):
        pygame.draw.rect(screen, quit_hover_color, quit_button_rect)
    else:
        pygame.draw.rect(screen, quit_color, quit_button_rect)
    pygame.draw.rect(screen, (255, 255, 255), quit_button_rect, 3)
    quit_text = font_medium.render("QUIT", True, (255, 255, 255))
    quit_text_rect = quit_text.get_rect(center=quit_button_rect.center)
    screen.blit(quit_text, quit_text_rect)

