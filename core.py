import time
import pyautogui
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def perform_click(x: int, y: int, interval: float = 0.1):
    """Executes a mouse click with input validation and fail-safes."""
    try:
        if not isinstance(x, int) or not isinstance(y, int):
            raise ValueError(f"Coordinates must be integers, got ({type(x)}, {type(y)})")
        
        screen_width, screen_height = pyautogui.size()
        if not (0 <= x <= screen_width and 0 <= y <= screen_height):
            raise ValueError(f"Coordinates ({x}, {y}) out of screen bounds")

        pyautogui.click(x, y)
        time.sleep(max(0, interval))
        
    except pyautogui.FailSafeException:
        logger.error("Fail-safe triggered: mouse moved to corner")
    except pyautogui.PyAutoGUIException as e:
        logger.error(f"PyAutoGUI internal error: {e}")
    except ValueError as e:
        logger.warning(f"Validation error: {e}")
    except Exception as e:
        logger.critical(f"Unexpected error during click: {e}")

def start_autoclicker(target_x: int, target_y: int, iterations: int):
    """Main loop execution with iteration limits."""
    if iterations <= 0:
        logger.warning("Iterations must be positive")
        return

    for i in range(iterations):
        logger.info(f"Execution {i + 1}/{iterations}")
        perform_click(target_x, target_y)
