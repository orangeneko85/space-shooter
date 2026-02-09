import os
import pygame

# Initialize all Pygame modules (sound, display, fonts, etc.)
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Create an 800x600 window, returns a Surface object (you draw things on it)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

# Set the window title
pygame.display.set_caption("2D Shooting Game")

# Create a clock to control the game loop speed
clock = pygame.time.Clock()

# Player images
_base_dir = os.path.dirname(os.path.abspath(__file__))
_img_dir = os.path.join(_base_dir, "images")
_stop_raw = pygame.image.load(os.path.join(_img_dir, "player_ship_stop.PNG")).convert_alpha()
_moving_raw = pygame.image.load(os.path.join(_img_dir, "player_ship_moving.PNG")).convert_alpha()
# Scale stop to 70x70; scale moving so ship body is same size, flames extend beyond
_moving_h = int(_moving_raw.get_height() * 70 / _stop_raw.get_height())
PLAYER_IMG_STOP = pygame.transform.rotate(
    pygame.transform.scale(_stop_raw, (70, 70)), 180,
)
PLAYER_IMG_MOVING = pygame.transform.rotate(
    pygame.transform.scale(_moving_raw, (70, _moving_h)), 180,
)
SHIELD_IMG = pygame.transform.scale(
    pygame.image.load(os.path.join(_img_dir, "shield.PNG")).convert_alpha(),
    (90, 90),
)

# Background images (scaled to screen size)
BG_IMAGES = [
    pygame.transform.scale(
        pygame.image.load(os.path.join(_img_dir, f"background{i}.PNG")).convert(),
        (SCREEN_WIDTH, SCREEN_HEIGHT),
    )
    for i in range(1, 4)
]

# Fonts
font = pygame.font.SysFont(None, 36)
small_font = pygame.font.SysFont(None, 28)
game_over_font = pygame.font.SysFont(None, 72)
countdown_font = pygame.font.SysFont(None, 120)
title_font = pygame.font.SysFont(None, 64)
pause_title_font = pygame.font.SysFont(None, 72)

# Colors
SHIELD_COLOR = (135, 206, 250)  # Light blue
BUTTON_COLOR = (50, 150, 50)
BUTTON_HOVER_COLOR = (80, 200, 80)
QUIT_BUTTON_COLOR = (150, 50, 50)
QUIT_BUTTON_HOVER_COLOR = (200, 80, 80)
NEUTRAL_BUTTON_COLOR = (80, 80, 150)
NEUTRAL_BUTTON_HOVER_COLOR = (110, 110, 200)
TOGGLE_ON_COLOR = (50, 150, 50)
TOGGLE_ON_HOVER = (80, 200, 80)
TOGGLE_OFF_COLOR = (100, 100, 100)
TOGGLE_OFF_HOVER = (140, 140, 140)

# Player constants
PLAYER_SIZE = 70
PLAYER_SPEED_START = 4
PLAYER_SPEED_MAX = 10
HP_MAX = 3
SHIELD_MAX = 3

# Ammo constants
AMMO_MAX = 30

# Bullet constants
BULLET_WIDTH = 16
BULLET_HEIGHT = 30
BULLET_SPEED = 8
_player_bullet_raw = pygame.image.load(os.path.join(_img_dir, "player_bullet.PNG")).convert_alpha()
PLAYER_BULLET_IMG = pygame.transform.scale(_player_bullet_raw, (BULLET_WIDTH, BULLET_HEIGHT))

# Enemy constants
ENEMY_SIZE = 70
ENEMY_SPEED_START = 1.5
ENEMY_SPEED_MAX = 8
SPAWN_INTERVAL_START = 90
SPAWN_INTERVAL_MIN = 15
DIFFICULTY_RAMP = 0.002

# Enemy ship images (scaled to 70x70, rotated so nose faces down)
_enemy_raw = pygame.image.load(os.path.join(_img_dir, "enemy_ship.PNG")).convert_alpha()
_enemy_pro_raw = pygame.image.load(os.path.join(_img_dir, "enemy_ship_pro.PNG")).convert_alpha()
ENEMY_IMG = pygame.transform.scale(_enemy_raw, (ENEMY_SIZE, ENEMY_SIZE))
ENEMY_IMG_PRO = pygame.transform.scale(_enemy_pro_raw, (ENEMY_SIZE, ENEMY_SIZE))

# Enemy bullet constants
ENEMY_BULLET_W = 22
ENEMY_BULLET_H = 35
_enemy_bullet_raw = pygame.image.load(os.path.join(_img_dir, "enemy_bullet.PNG")).convert_alpha()
ENEMY_BULLET_IMG = pygame.transform.rotate(
    pygame.transform.scale(_enemy_bullet_raw, (ENEMY_BULLET_W, ENEMY_BULLET_H)), 180,
)
ENEMY_BULLET_SPEED_MULT = 2.0         # Enemy bullets are 2x enemy speed
ENEMY_BURST_MAX = 3            # Max burst count
ENEMY_BURST_DELAY = 6          # Frames between each bullet in a burst

# Explosion effect
EXPLOSION_SIZE = 70
EXPLOSION_DURATION = 30  # 0.5 seconds at 60 FPS
_explosion_raw = pygame.image.load(os.path.join(_img_dir, "explosion.PNG")).convert_alpha()
EXPLOSION_IMG = pygame.transform.scale(_explosion_raw, (EXPLOSION_SIZE, EXPLOSION_SIZE))

# Meteoroid constants
METEOROID_SIZE = 70
METEOROID_SPAWN_START = 300   # 5 seconds at 60 FPS
METEOROID_SPAWN_MIN = 120     # 2 seconds at 60 FPS
_meteoroid_raw = pygame.image.load(os.path.join(_img_dir, "meteoroid.PNG")).convert_alpha()
METEOROID_IMG = pygame.transform.scale(_meteoroid_raw, (METEOROID_SIZE, METEOROID_SIZE))

# Item size (half of enemy ship)
ITEM_SIZE = ENEMY_SIZE // 2
ITEM_HALF = ITEM_SIZE // 2

# Ammo drop constants
DROP_CHANCE_START = 0.6
DROP_CHANCE_MAX = 0.8
DROP_RADIUS = ITEM_HALF
AMMO_IMG = pygame.transform.scale(
    pygame.image.load(os.path.join(_img_dir, "ammo.PNG")).convert_alpha(),
    (ITEM_SIZE, ITEM_SIZE),
)

# Supply pack constants
SUPPLY_RADIUS = ITEM_HALF
SUPPLY_IMG = pygame.transform.scale(
    pygame.image.load(os.path.join(_img_dir, "supply.PNG")).convert_alpha(),
    (ITEM_SIZE, ITEM_SIZE),
)
SUPPLY_LIFETIME = 600         # 10 seconds at 60 FPS
SUPPLY_MAX_ON_SCREEN = 2
SUPPLY_CHANCE_START = 0.2
SUPPLY_CHANCE_MAX = 0.4

# Notification constants
NOTIFICATION_DURATION = 60

# --- Button layouts ---
BUTTON_WIDTH = 160
BUTTON_HEIGHT = 60
BUTTON_GAP = 30

# Menu buttons (three side by side)
MENU_BTN_WIDTH = 140
total_menu_w = MENU_BTN_WIDTH * 3 + BUTTON_GAP * 2
menu_start_x = SCREEN_WIDTH // 2 - total_menu_w // 2
MENU_BTN_Y = SCREEN_HEIGHT // 2 - BUTTON_HEIGHT // 2 + 40
start_button = pygame.Rect(
    menu_start_x, MENU_BTN_Y,
    MENU_BTN_WIDTH, BUTTON_HEIGHT,
)
settings_button = pygame.Rect(
    menu_start_x + MENU_BTN_WIDTH + BUTTON_GAP, MENU_BTN_Y,
    MENU_BTN_WIDTH, BUTTON_HEIGHT,
)
quit_button = pygame.Rect(
    menu_start_x + (MENU_BTN_WIDTH + BUTTON_GAP) * 2, MENU_BTN_Y,
    MENU_BTN_WIDTH, BUTTON_HEIGHT,
)

# Settings screen buttons (stacked vertically)
SETTINGS_BTN_WIDTH = 260
SETTINGS_BTN_HEIGHT = 50
SETTINGS_BTN_GAP = 20
settings_start_y = SCREEN_HEIGHT // 2 - 110
reset_score_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
reset_time_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
bg_toggle_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + (SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP) * 2,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
difficulty_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + (SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP) * 3,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
mute_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + (SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP) * 4,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)
settings_back_button = pygame.Rect(
    SCREEN_WIDTH // 2 - SETTINGS_BTN_WIDTH // 2,
    settings_start_y + (SETTINGS_BTN_HEIGHT + SETTINGS_BTN_GAP) * 5,
    SETTINGS_BTN_WIDTH, SETTINGS_BTN_HEIGHT,
)

# Difficulty screen buttons
DIFF_BTN_WIDTH = 300
DIFF_BTN_HEIGHT = 50
DIFF_BTN_GAP = 20
diff_start_y = SCREEN_HEIGHT // 2 - 40
enemy_bullets_toggle = pygame.Rect(
    SCREEN_WIDTH // 2 - DIFF_BTN_WIDTH // 2,
    diff_start_y,
    DIFF_BTN_WIDTH, DIFF_BTN_HEIGHT,
)
player_shield_toggle = pygame.Rect(
    SCREEN_WIDTH // 2 - DIFF_BTN_WIDTH // 2,
    diff_start_y + DIFF_BTN_HEIGHT + DIFF_BTN_GAP,
    DIFF_BTN_WIDTH, DIFF_BTN_HEIGHT,
)
meteoroid_toggle = pygame.Rect(
    SCREEN_WIDTH // 2 - DIFF_BTN_WIDTH // 2,
    diff_start_y + (DIFF_BTN_HEIGHT + DIFF_BTN_GAP) * 2,
    DIFF_BTN_WIDTH, DIFF_BTN_HEIGHT,
)
diff_back_button = pygame.Rect(
    SCREEN_WIDTH // 2 - DIFF_BTN_WIDTH // 2,
    diff_start_y + (DIFF_BTN_HEIGHT + DIFF_BTN_GAP) * 3,
    DIFF_BTN_WIDTH, DIFF_BTN_HEIGHT,
)

# Game over buttons (two side by side)
GO_BUTTON_Y = SCREEN_HEIGHT // 2 + 210
go_menu_button = pygame.Rect(
    SCREEN_WIDTH // 2 - BUTTON_WIDTH - BUTTON_GAP // 2,
    GO_BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT,
)
go_quit_button = pygame.Rect(
    SCREEN_WIDTH // 2 + BUTTON_GAP // 2,
    GO_BUTTON_Y, BUTTON_WIDTH, BUTTON_HEIGHT,
)

# Pause buttons (three stacked vertically)
PAUSE_BTN_WIDTH = 200
PAUSE_BTN_HEIGHT = 50
PAUSE_BTN_GAP = 20
pause_center_y = SCREEN_HEIGHT // 2 + 20
pause_continue_button = pygame.Rect(
    SCREEN_WIDTH // 2 - PAUSE_BTN_WIDTH // 2,
    pause_center_y - PAUSE_BTN_HEIGHT - PAUSE_BTN_GAP,
    PAUSE_BTN_WIDTH, PAUSE_BTN_HEIGHT,
)
pause_restart_button = pygame.Rect(
    SCREEN_WIDTH // 2 - PAUSE_BTN_WIDTH // 2,
    pause_center_y,
    PAUSE_BTN_WIDTH, PAUSE_BTN_HEIGHT,
)
pause_menu_button = pygame.Rect(
    SCREEN_WIDTH // 2 - PAUSE_BTN_WIDTH // 2,
    pause_center_y + PAUSE_BTN_HEIGHT + PAUSE_BTN_GAP,
    PAUSE_BTN_WIDTH, PAUSE_BTN_HEIGHT,
)

# --- Sound ---
_sound_dir = os.path.join(_base_dir, "sound")
BUTTON_SOUND = pygame.mixer.Sound(os.path.join(_sound_dir, "button.mp3"))
SHIP_SOUND = pygame.mixer.Sound(os.path.join(_sound_dir, "space_ship.mp3"))
PLAYER_SHOOT_SOUND = pygame.mixer.Sound(os.path.join(_sound_dir, "shoot_player.mp3"))
ENEMY_SHOOT_SOUND = pygame.mixer.Sound(os.path.join(_sound_dir, "shoot_enemy.mp3"))
PICKUP_SOUND = pygame.mixer.Sound(os.path.join(_sound_dir, "item-pick-up.mp3"))
EXPLOSION_SOUND = pygame.mixer.Sound(os.path.join(_sound_dir, "explosion.mp3"))
pygame.mixer.set_reserved(1)  # Reserve channel 0 for ship engine loop
ship_channel = pygame.mixer.Channel(0)
ALL_SOUNDS = [BUTTON_SOUND, SHIP_SOUND, PLAYER_SHOOT_SOUND, ENEMY_SHOOT_SOUND, PICKUP_SOUND, EXPLOSION_SOUND]

# Mapping of game states to their UI buttons (for click sound)
STATE_BUTTONS = {
    "menu": [start_button, settings_button, quit_button],
    "settings": [reset_score_button, reset_time_button, bg_toggle_button, difficulty_button, mute_button, settings_back_button],
    "difficulty": [enemy_bullets_toggle, player_shield_toggle, meteoroid_toggle, diff_back_button],
    "game_over": [go_menu_button, go_quit_button],
    "paused": [pause_continue_button, pause_restart_button, pause_menu_button],
}
