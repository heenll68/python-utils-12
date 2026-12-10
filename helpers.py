import time
import pyautogui
from typing import Tuple, Optional

def get_click_coordinates() -> Tuple[int, int]:
    """Retrieve the current mouse cursor position.

    Returns:
        Tuple[int, int]: A tuple containing the x and y coordinates.
    """
    x, y = pyautogui.position()
    return (int(x), int(y))

def perform_click(x: int, y: int, interval: float = 0.1) -> None:
    """Execute a mouse click at specified coordinates.

    Args:
        x: The horizontal coordinate.
        y: The vertical coordinate.
        interval: Time in seconds to wait after the click.
    """
    pyautogui.click(x=x, y=y)
    time.sleep(interval)

def validate_coordinates(x: int, y: int) -> bool:
    """Check if coordinates are within screen boundaries.

    Args:
        x: The horizontal coordinate.
        y: The vertical coordinate.

    Returns:
        bool: True if valid, False otherwise.
    """
    screen_width, screen_height = pyautogui.size()
    return 0 <= x <= screen_width and 0 <= y <= screen_height

def wait_for_ready(seconds: int = 3) -> None:
    """Pause execution to allow user preparation.

    Args:
        seconds: Duration of the delay in seconds.
    """
    time.sleep(seconds)