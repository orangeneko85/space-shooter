# 2D Shooting Game

A 2D top-down survival shooting game built entirely with [Claude Code](https://claude.ai/claude-code) and Python Pygame.

## Screenshots

![Screenshot 1](screenshot/Screenshot1.png)

![Screenshot 2](screenshot/Screenshot2.png)

## About

This game was programmed through conversational collaboration with Claude Code (Anthropic's AI coding assistant). Every feature — from the basic game loop to the full menu system — was developed incrementally through natural language instructions.

## Gameplay

You control a spaceship at the center of the screen. Enemy ships spawn from the top and move downward. Your goal is to survive as long as possible while scoring points by destroying enemies.

### Core Mechanics

- **HP System**: You start with 3 HP (shown as red hearts in the top-right corner). Lose all HP and the game is over.
- **Shield System**: You start with 1 shield (light blue circles below hearts). Shields absorb one hit before HP takes damage. You can hold up to 3 shields. When shielded, a shield sprite appears around your ship.
- **Ammo System**: You have 30 bullets max (shown in the top-left). Shoot to consume ammo. Pick up ammo crates dropped by defeated enemies to replenish.
- **Melee Kill**: When you have no ammo, colliding with an enemy counts as a kill (grants 10 bullets and score), but you still take damage.
- **Supply Packs**: Supply crates appear randomly on the field (max 2 at a time, last 10 seconds). They blink when about to expire. Pick one up for a random reward:
  - 1/3 chance: +1 HP
  - 1/3 chance: +1 Shield
  - 1/3 chance: Full ammo refill
- **Meteoroids**: When enabled, meteoroids fall from the top of the screen. They can be destroyed by shooting them (+5 score) or they damage you on contact. Spawn rate increases with difficulty.

### Difficulty Scaling

The game gets harder over time:

- Enemy spawn rate increases
- Enemy movement speed increases
- Player movement speed increases (to compensate)
- Ammo drop chance increases (60% up to 80%)
- Supply pack drop chance increases (20% up to 40%)
- Enemy bullet burst count increases (1 to 3) if enemy bullets are enabled
- Meteoroid spawn rate increases if meteoroids are enabled

### Difficulty Settings

Configurable options in **Settings > Difficulty**:

- **Enemy Bullets** (default: OFF) - Enemies fire bullets when they spawn. Burst count scales from single shot to triple shot as difficulty ramps up. You can shoot down enemy bullets to destroy them and recover 2 ammo.
- **Player Shield** (default: ON) - Toggle the shield system on or off. When off, supply packs give 50% chance HP / 50% chance ammo instead.
- **Meteoroids** (default: OFF) - Meteoroids fall from the sky as additional obstacles. They can be destroyed for +5 score.

### Persistence

Best score and best survival time are saved to `save_data.json` and displayed on the main menu and game over screen. You can reset them in Settings.

## Controls

| Key | Action |
|-----|--------|
| Arrow Keys | Move player (up / down / left / right) |
| Space | Shoot bullet |
| ESC | Pause game (while playing) |

## Menus

- **Main Menu**: START, SETTINGS, QUIT
- **Pause Menu** (ESC during gameplay): CONTINUE (3s countdown), RESTART, MENU
- **Game Over**: Shows final score and survival time, MENU and QUIT buttons
- **Settings**: Reset best score, reset best time, background toggle, difficulty options, mute toggle

### Settings Options

- **Reset Best Score** - Reset your saved high score to 0
- **Reset Best Time** - Reset your saved best survival time to 0
- **Background** - Cycle through 3 different space-themed backgrounds (1/3, 2/3, 3/3)
- **Difficulty** - Open the difficulty settings submenu (enemy bullets, player shield, meteoroids)
- **Mute** (default: OFF) - Toggle all game sound effects on or off. When muted, all audio is silenced. Your preference is saved to `save_data.json`.

All settings are persisted to `save_data.json`.

## Assets

All image assets were generated with **ChatGPT**. All sound effects were sourced from **[Pixabay](https://pixabay.com/)**.

### Images

All images are located in the `images/` directory.

| Preview | File | Description |
|---------|------|-------------|
| ![player_ship_stop](images/player_ship_stop.PNG) | `player_ship_stop.PNG` | Player ship (idle state) |
| ![player_ship_moving](images/player_ship_moving.PNG) | `player_ship_moving.PNG` | Player ship (moving state, with engine flames) |
| ![shield](images/shield.PNG) | `shield.PNG` | Shield effect displayed around the player ship |
| ![player_bullet](images/player_bullet.PNG) | `player_bullet.PNG` | Bullet fired by the player |
| ![enemy_ship](images/enemy_ship.PNG) | `enemy_ship.PNG` | Standard enemy ship |
| ![enemy_ship_pro](images/enemy_ship_pro.PNG) | `enemy_ship_pro.PNG` | Advanced enemy ship (fires max burst of 3 bullets) |
| ![enemy_bullet](images/enemy_bullet.PNG) | `enemy_bullet.PNG` | Bullet fired by enemy ships |
| ![meteoroid](images/meteoroid.PNG) | `meteoroid.PNG` | Meteoroid obstacle that falls from the sky |
| ![explosion](images/explosion.PNG) | `explosion.PNG` | Explosion effect on destruction |
| ![ammo](images/ammo.PNG) | `ammo.PNG` | Ammo crate dropped by defeated enemies |
| ![supply](images/supply.PNG) | `supply.PNG` | Supply pack with random reward (HP, shield, or ammo) |
| ![background1](images/background1.PNG) | `background1.PNG` | Space background theme 1 |
| ![background2](images/background2.PNG) | `background2.PNG` | Space background theme 2 |
| ![background3](images/background3.PNG) | `background3.PNG` | Space background theme 3 |

### Sound Effects

All sound files are located in the `sound/` directory.

| File | Description |
|------|-------------|
| `button.mp3` | Played when any UI button is clicked |
| `space_ship.mp3` | Engine sound, loops continuously while the player ship is moving |
| `shoot_player.mp3` | Played when the player fires a bullet |
| `shoot_enemy.mp3` | Played when an enemy ship fires a bullet |
| `item-pick-up.mp3` | Played when the player picks up an ammo crate or supply pack |
| `explosion.mp3` | Played when any explosion occurs (enemy destroyed, meteoroid destroyed, player death) |

## Requirements

- macOS (this tutorial is for macOS users)
- Internet connection (to download dependencies)

> Python and Pygame will be automatically installed by uv. You don't need to install them manually.

## Getting Started (macOS Beginner Guide)

Follow these steps to run the game, even if you've never used the terminal before.

### Step 1: Open Terminal

1. Press `Command (⌘) + Space` on your keyboard to open Spotlight search
2. Type `Terminal`
3. Press Enter. A terminal window will open (a black or white text interface)

### Step 2: Install uv (Python Package Manager)

Copy and paste the following command into the terminal, then press Enter:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

After installation completes, **close the terminal window and open a new one** (this is required for the `uv` command to work).

### Step 3: Download the Game

#### Option A: Download ZIP (Recommended for Beginners)

1. On the GitHub page, click the green **Code** button
2. Select **Download ZIP**
3. Once downloaded, double-click the ZIP file to extract it
4. Remember where you extracted the folder (e.g., in your Downloads folder)

#### Option B: Use Git (If You Have Git Installed)

```bash
git clone <repository-url>
```

### Step 4: Navigate to the Game Folder in Terminal

If you extracted the game to your Downloads folder, type in the terminal:

```bash
cd ~/Downloads/2d_python_shooting_game-main
```

> **Tip**: If the folder name is different, adjust accordingly. You can also type `cd ` (with a space after cd), then drag and drop the folder into the terminal window — it will automatically fill in the path.

### Step 5: Run the Game

Type the following command in the terminal and press Enter:

```bash
uv run python main.py
```

On the first run, uv will automatically download Python and Pygame. This may take a few seconds to a minute. After that, the game window will appear.

### Troubleshooting

**Q: I see "uv: command not found"**

A: You probably didn't reopen the terminal. Close the current terminal window, open a new one, and try again.

**Q: I see "No such file or directory"**

A: The folder path is incorrect. Make sure you've `cd` into the correct game folder. You can use the `ls` command to see what files are in the current folder — you should see `main.py`.

**Q: The game window doesn't appear**

A: Check if there are any error messages in the terminal. If you see red text, it might be a network issue preventing dependencies from downloading.
