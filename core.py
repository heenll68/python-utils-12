import time
import pyautogui
import random
from typing import Tuple

def perform_random_click(x: int, y: int, jitter: int = 5) -> None:
    """Performs a click with minor positional randomization."""
    target_x = x + random.randint(-jitter, jitter)
    target_y = y + random.randint(-jitter, jitter)
    pyautogui.click(x=target_x, y=target_y)

def humanized_sleep(min_sec: float, max_sec: float) -> None:
    """Sleeps for a random duration to mimic human behavior."""
    time.sleep(random.uniform(min_sec, max_sec))

def get_screen_center() -> Tuple[int, int]:
    """Calculates the center coordinates of the primary display."""
    width, height = pyautogui.size()
    return width // 2, height // 2

def safe_move_and_click(x: int, y: int, duration: float = 0.2) -> None:
    """Moves mouse to coordinates and clicks with duration delay."""
    pyautogui.moveTo(x, y, duration=duration, tween=pyautogui.easeInOutQuad)
    pyautogui.click()

if __name__ == '__main__':
    # Example usage pattern
    cx, cy = get_screen_center()
    perform_random_click(cx, cy)
    humanized_sleep(0.5, 1.5)