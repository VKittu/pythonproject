# levels.py

# --------------------
# Level Configuration
# --------------------

LEVELS = {
    "Easy": {
        "speed": 10,
        "color": (0, 255, 0)  # Green
    },
    "Hard": {
        "speed": 18,
        "color": (255, 165, 0)  # Orange
    },
    "Very Hard": {
        "speed": 25,
        "color": (255, 0, 0)  # Red
    }
}

# ✅ This is required by main.py
def get_level_config(level_name):
    return LEVELS.get(level_name, LEVELS["Easy"])
