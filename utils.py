# utils.py

import pygame
import os
from config import FONT_NAME, FONT_SIZE, HIGH_SCORE_FILE, WHITE

# --------------------
# ✅ Draw Text on Screen
# --------------------
def draw_text(screen, message, x, y):
    font = pygame.font.SysFont(FONT_NAME, FONT_SIZE)
    text = font.render(message, True, WHITE)
    screen.blit(text, [x, y])

# --------------------
# ✅ Pause/Resume Logic
# --------------------
def pause_game(screen):
    paused = True
    while paused:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                elif event.key == pygame.K_q:
                    pygame.quit()
                    quit()
        screen.fill((0, 0, 0))
        draw_text(screen, "Game Paused. Press C to continue or Q to quit.", 50, 180)
        pygame.display.update()

# --------------------
# ✅ High Score Functions
# --------------------
def load_high_score():
    if not os.path.exists(HIGH_SCORE_FILE):
        return 0
    with open(HIGH_SCORE_FILE, 'r') as file:
        try:
            return int(file.read())
        except:
            return 0

def save_high_score(score):
    with open(HIGH_SCORE_FILE, 'w') as file:
        file.write(str(score))

# --------------------
# ✅ Play Sound Effect
# --------------------
def play_sound(sound_path):
    try:
        sound = pygame.mixer.Sound(sound_path)
        sound.play()
    except Exception as e:
        print(f"Sound error: {e}")
