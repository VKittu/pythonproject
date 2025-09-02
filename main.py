# main.py
import pygame
import time
import random
from config import *
from levels import get_level_config
from utils import draw_text, pause_game, load_high_score, save_high_score, play_sound

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(GAME_TITLE)
font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)
clock = pygame.time.Clock()

# --------------------
# Draw Snake
# --------------------
def draw_snake(snake_blocks, color):
    for block in snake_blocks:
        pygame.draw.rect(screen, color, [block[0], block[1], BLOCK_SIZE, BLOCK_SIZE])

# --------------------
# Draw Obstacles
# --------------------
def draw_obstacles(obstacles):
    for obs in obstacles:
        pygame.draw.rect(screen, BLUE, [obs[0], obs[1], BLOCK_SIZE, BLOCK_SIZE])

# --------------------
# Choose Level Screen
# --------------------
def choose_level():
    choosing = True
    while choosing: 
        screen.fill(BLACK)
        draw_text(screen, "PRESENTING BY VISHU:", 122, 82)
        draw_text(screen, "Choose Level:", 200, 100)
        draw_text(screen, "E - Easy", 220, 150)
        draw_text(screen, "H - Hard", 220, 190)
        draw_text(screen, "V - Very Hard", 220, 230)
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_e:
                    return "Easy"
                elif event.key == pygame.K_h:
                    return "Hard"
                elif event.key == pygame.K_v:
                    return "Very Hard"

# --------------------
# Game Loop
# --------------------
def game_loop():
    print("GAME STARTED")  # Debug check
    level = choose_level()
    config = get_level_config(level)
    snake_color = config['color']
    speed = config['speed']
    obstacles = OBSTACLES[level]

    # Load background music
    try:
        pygame.mixer.music.load(BACKGROUND_MUSIC)
        pygame.mixer.music.play(-1)
    except:
        print("Background music not loaded.")

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    dx = 0
    dy = 0
    snake = []
    length = 1
    foodx = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / 20.0) * 20.0
    foody = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / 20.0) * 20.0
    score = 0
    high_score = load_high_score()
    game_over = False
    game_close = False

    while not game_over:

        while game_close:
            screen.fill(BLACK)
            draw_text(screen, f"Game Over! Score: {score} High Score: {high_score}", 100, 150)
            draw_text(screen, "Press C to Play Again or Q to Quit", 100, 200)
            pygame.display.update()
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    dx = -BLOCK_SIZE
                    dy = 0
                elif event.key == pygame.K_RIGHT:
                    dx = BLOCK_SIZE
                    dy = 0
                elif event.key == pygame.K_UP:
                    dy = -BLOCK_SIZE
                    dx = 0
                elif event.key == pygame.K_DOWN:
                    dy = BLOCK_SIZE
                    dx = 0
                elif event.key == pygame.K_p:
                    pause_game(screen)

        # Wall collision
        if x >= SCREEN_WIDTH or x < 0 or y >= SCREEN_HEIGHT or y < 0:
            play_sound(GAME_OVER_SOUND)
            game_close = True

        x += dx
        y += dy
        screen.fill(BLACK)

        # Draw food
        pygame.draw.rect(screen, RED, [foodx, foody, BLOCK_SIZE, BLOCK_SIZE])

        # Draw obstacles
        draw_obstacles(obstacles)

        # Snake mechanics
        snake_head = [x, y]
        snake.append(snake_head)
        if len(snake) > length:
            del snake[0]

        # Self collision
        for block in snake[:-1]:
            if block == snake_head:
                play_sound(GAME_OVER_SOUND)
                game_close = True

        # Obstacle collision
        if snake_head in obstacles:
            play_sound(GAME_OVER_SOUND)
            game_close = True

        draw_snake(snake, snake_color)

        # Display scores
        draw_text(screen, f"Score: {score}", 10, 10)
        draw_text(screen, f"High Score: {high_score}", 450, 10)

        pygame.display.update()

        # Food collision
        if x == foodx and y == foody:
            foodx = round(random.randrange(0, SCREEN_WIDTH - BLOCK_SIZE) / 20.0) * 20.0
            foody = round(random.randrange(0, SCREEN_HEIGHT - BLOCK_SIZE) / 20.0) * 20.0
            length += 1
            score += 10
            play_sound(EAT_SOUND)
            if score > high_score:
                high_score = score
                save_high_score(high_score)

        clock.tick(speed)

    pygame.quit()
    quit()

# --------------------
# Run the Game
# --------------------
game_loop()
