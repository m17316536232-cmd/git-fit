# window
WIDTH = 960
HEIGHT = 640
FPS = 60
FINISH_CUSHION = 0.20
TITLE = "Git Fit"

# color
BG_COLOR = (8, 12, 28)
TEXT_COLOR = (235, 240, 255)
BAR_BG = (25, 35, 55)
BAR_FILL = (65, 175, 245)
BAR_BORDER = (235, 240, 255)
TARGET_COLOR = (100, 240, 130)
DANGER_COLOR = (255, 85, 85)
RISK_COLOR = (255, 190, 70)
SNOW_COLOR = (100, 230, 255)
BARBELL_COLOR = (180, 192, 210)

# layout parameter
BAR_W = 60
BAR_H = 300
BAR_TOP = 160
BAR_BOTTOM = BAR_TOP + BAR_H
LEFT_BAR_X = 80
RIGHT_BAR_X = WIDTH - BAR_W - LEFT_BAR_X
BARBELL_LEFT_X = 240
BARBELL_RIGHT_X = 720
BARBELL_MIDDLE_X = 480
LEFT_HEIGHT_X = 110
RIGHT_HEIGHT_X = 850
HEIGHT_Y = 490

# game conditions
STATE_READY = "ready"
STATE_LIFTING = "lifting"
STATE_CHOICE = "choice"
STATE_FAILED = "failed"
STATE_DONE = "done"

#
TOTAL_SETS = 3
TOTAL_REPS = 5

# hud layout
MID_X = WIDTH // 2
HUD_MARGIN = 48
KEY_Y = 535
HINT_Y = 610

# hud colors
HUD_LINE = (56, 72, 100)
MUTED_COLOR = (156, 174, 200)

# panel
PANEL_BG = (17, 25, 43)
PANEL_SIZE = (640, 320)
OVERLAY_ALPHA = 170

# snowfall settings
SNOW_START_HEIGHT = 130.0

SNOW_SPEED = {
    4: 48.75,
    5: 56.25,
}

SNOW_INTERVAL = {
    4: 0.87,
    5: 0.53,
}

SNOW_BASE_IMPACT = 1.0
SNOW_DISTANCE_FACTOR = 8.0
SNOW_RECOVERY_TIME = 0.35

# snowflake appearance
SNOW_RADIUS = 10
SNOW_LINE_WIDTH = 3

# horizontal spawn range
SNOW_MIN_T = 0.06
SNOW_MAX_T = 0.94

# ending    finally done!!!!!
STATE_CHRISTMAS = "christmas"

CHRISTMAS_GOLD = (255, 213, 144)
CHRISTMAS_TEXT_X = 525
CHRISTMAS_FADE_TIME = 1.5

#
REPS = [
    {"weight": 40, "fast": 33.75, "slow": 33.75, "min_h": 70, "max_h": 95, "max_diff": 30, "end_diff": 15, "time": 6.7,
     "reward": 10, "snow": 0},
    {"weight": 60, "fast": 37.5, "slow": 33, "min_h": 72, "max_h": 94, "max_diff": 26, "end_diff": 12, "time": 6.0,
     "reward": 15, "snow": 0},
    {"weight": 80, "fast": 40.5, "slow": 31.5, "min_h": 75, "max_h": 93, "max_diff": 22, "end_diff": 10, "time": 5.3,
     "reward": 20, "snow": 0},
    {"weight": 100, "fast": 39, "slow": 32.25, "min_h": 75, "max_h": 93, "max_diff": 24, "end_diff": 10, "time": 6.0,
     "reward": 25, "snow": 2},
    {"weight": 120, "fast": 40.5, "slow": 30.75, "min_h": 78, "max_h": 92, "max_diff": 22, "end_diff": 8, "time": 6.0,
     "reward": 30, "snow": 4},
]
