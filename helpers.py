import time
import pyautogui
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger('python-utils-12')

def safe_click(x: int, y: int, interval: float = 0.1):
    """Perform mouse click with boundary checks and delay."""
    screen_w, screen_h = pyautogui.size()
    if 0 <= x <= screen_w and 0 <= y <= screen_h:
        pyautogui.moveTo(x, y)
        pyautogui.click()
        time.sleep(interval)
    else:
        logger.warning(f"Coordinates ({x}, {y}) out of screen bounds")

def get_mouse_position() -> tuple:
    """Return current mouse X, Y coordinates."""
    return pyautogui.position()

def batch_click(points: list, delay: float = 0.5):
    """Execute clicks on a sequence of coordinates."""
    for x, y in points:
        safe_click(x, y)
        time.sleep(delay)

def countdown(seconds: int):
    """Blocking sleep with console notification."""
    for i in range(seconds, 0, -1):
        print(f"Starting in {i}...", end='\r')
        time.sleep(1)
    print("Starting now!         ")