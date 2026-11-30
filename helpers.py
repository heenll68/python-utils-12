import time
import random
from typing import Tuple

def get_random_delay(min_ms: int, max_ms: int) -> float:
    """Calculates a random delay between min and max milliseconds."""
    return random.uniform(min_ms, max_ms) / 1000.0

def sleep_jitter(base_delay: float, jitter_percentage: float = 0.1) -> None:
    """Adds a small random variation to the sleep time to mimic human behavior."""
    variation = base_delay * jitter_percentage
    sleep_time = base_delay + random.uniform(-variation, variation)
    time.sleep(max(0, sleep_time))

def validate_coordinates(x: int, y: int, screen_size: Tuple[int, int]) -> bool:
    """Ensures coordinates are within the screen boundaries."""
    width, height = screen_size
    return 0 <= x < width and 0 <= y < height

def format_runtime(seconds: float) -> str:
    """Formats duration into a readable h:m:s string."""
    m, s = divmod(int(seconds), 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"