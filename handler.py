import logging
import pyautogui
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def safe_click(x: int, y: int, interval: float = 0.1):
    """
    Executes a mouse click with boundary and system error handling.
    """
    screen_width, screen_height = pyautogui.size()

    try:
        # Validate coordinates are within screen bounds
        if not (0 <= x < screen_width and 0 <= y < screen_height):
            raise ValueError(f"Coordinates ({x}, {y}) outside screen bounds ({screen_width}x{screen_height})")

        # Perform the click
        pyautogui.click(x, y)
        time.sleep(interval)

    except pyautogui.FailSafeException:
        logger.error("Fail-safe triggered by user. Exiting click sequence.")
        raise
    except pyautogui.PyAutoGUIException as e:
        logger.error(f"PyAutoGUI system error: {e}")
    except ValueError as e:
        logger.warning(f"Invalid coordinate attempt: {e}")
    except Exception as e:
        logger.exception(f"Unexpected error during click operation: {e}")

def batch_click_handler(coordinates: list):
    """
    Processes a sequence of clicks with error boundary checks.
    """
    if not isinstance(coordinates, list):
        logger.error("Input must be a list of coordinate tuples.")
        return

    for coord in coordinates:
        if len(coord) != 2:
            logger.warning(f"Skipping malformed coordinate set: {coord}")
            continue
        safe_click(coord[0], coord[1])