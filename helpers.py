import pyautogui
import time
import random
from typing import Tuple

def safe_click(x: int, y: int, interval: float = 0.1) -> None:
    """Performs a mouse click with randomized safety delay."""
    pyautogui.moveTo(x, y, duration=0.1)
    time.sleep(interval + random.uniform(0.01, 0.05))
    pyautogui.click()

def get_screen_center() -> Tuple[int, int]:
    """Calculates screen center coordinates."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def jitter_coordinates(x: int, y: int, radius: int = 5) -> Tuple[int, int]:
    """Adds random noise to coordinates for human-like movement."""
    new_x = x + random.randint(-radius, radius)
    new_y = y + random.randint(-radius, radius)
    return new_x, new_y

def sleep_random(min_sec: float, max_sec: float) -> None:
    """Waits for a random duration to prevent pattern detection."""
    time.sleep(random.uniform(min_sec, max_sec))

def move_and_click_randomized(x: int, y: int) -> None:
    """Combines jitter and safe click operations."""
    jx, jy = jitter_coordinates(x, y)
    safe_click(jx, jy)