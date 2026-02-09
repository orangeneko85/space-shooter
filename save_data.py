import json
import os


SAVE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "save_data.json")


def load_save_data():
    """Load best records and settings from file."""
    try:
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
            return (
                data.get("best_score", 0),
                data.get("best_time", 0),
                data.get("enemy_bullets_enabled", False),
                data.get("player_shield_enabled", True),
                data.get("bg_index", 0),
                data.get("meteoroid_enabled", False),
                data.get("muted", False),
            )
    except (FileNotFoundError, json.JSONDecodeError):
        return 0, 0, False, True, 0, False, False


def save_save_data(best_score, best_time, enemy_bullets_enabled, player_shield_enabled, bg_index=0, meteoroid_enabled=False, muted=False):
    """Save best records and settings to file."""
    with open(SAVE_FILE, "w") as f:
        json.dump({
            "best_score": best_score,
            "best_time": best_time,
            "enemy_bullets_enabled": enemy_bullets_enabled,
            "player_shield_enabled": player_shield_enabled,
            "bg_index": bg_index,
            "meteoroid_enabled": meteoroid_enabled,
            "muted": muted,
        }, f)


def format_time(frames):
    """Convert frames to mm:ss string."""
    total_sec = frames // 60
    return f"{total_sec // 60:02d}:{total_sec % 60:02d}"
