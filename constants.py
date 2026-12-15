import json
import os

CONFIG_FILE_NAME = "autoclicker_config.json"
DEFAULT_CPS = 10.0
DEFAULT_HOTKEY = "f6"
DEFAULT_BUTTON = "left"

DEFAULT_CONFIG = {
    "cps": DEFAULT_CPS,
    "hotkey": DEFAULT_HOTKEY,
    "button": DEFAULT_BUTTON,
    "hold_duration": 0.05,
    "randomization": 0.1
}

def load_settings(filepath: str = CONFIG_FILE_NAME) -> dict:
    """Load autoclicker configuration from JSON file or return defaults."""
    if not os.path.exists(filepath):
        return DEFAULT_CONFIG.copy()
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            return {**DEFAULT_CONFIG, **data}
    except (json.JSONDecodeError, IOError):
        return DEFAULT_CONFIG.copy()

def save_settings(config: dict, filepath: str = CONFIG_FILE_NAME) -> bool:
    """Save current autoclicker configuration to disk."""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4)
        return True
    except IOError:
        return False
