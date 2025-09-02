# config.py

# --------------------
# Game Configuration
# --------------------

# Screen size
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 400

# Snake block size
BLOCK_SIZE = 20

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
ORANGE = (255, 165, 0)

# Font settings
FONT_NAME = 'arial'
FONT_SIZE = 25

# File to save high score
HIGH_SCORE_FILE = 'highscore.txt'

# Game Title
GAME_TITLE = '🐍 Advanced Snake Game with Levels'

# Asset paths (you must have these in an `assets/` folder)
BACKGROUND_MUSIC = 'assets/music.mp3'
EAT_SOUND = 'assets/eat.wav'
GAME_OVER_SOUND = 'assets/gameover.wav'

# Obstacles for each level
OBSTACLES = {
    "Easy": [],
    "Hard": [
        (200, 200), (220, 200), (240, 200),
        (360, 160), (360, 180), (360, 200)
    ],
    "Very Hard": [
        (100, 100), (120, 100), (140, 100), (160, 100),
        (300, 300), (320, 300), (340, 300), (360, 300),
        (400, 100), (400, 120), (400, 140)
    ]
}
