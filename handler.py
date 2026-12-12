import logging
import time
from typing import Callable, Any

logger = logging.getLogger('python-utils-12')

class AutoclickerError(Exception):
    pass

class ClickLimitExceededError(AutoclickerError):
    pass

def safe_execute(func: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
    """Execute an autoclicker action with robust error handling for edge cases."""
    max_retries = 3
    delay = 0.1
    
    for attempt in range(1, max_retries + 1):
        try:
            return func(*args, **kwargs)
        except (PermissionError, OSError) as e:
            logger.error(f"System resource error on attempt {attempt}: {e}")
            if attempt == max_retries:
                raise AutoclickerError(f"Failed after {max_retries} attempts due to system error: {e}") from e
            time.sleep(delay * attempt)
        except Exception as e:
            logger.exception(f"Unexpected error in autoclicker handler: {e}")
            raise AutoclickerError(f"Critical failure: {e}") from e

def validate_click_rate(clicks_per_second: float) -> float:
    """Ensure click rate stays within safe operating boundaries."""
    if clicks_per_second <= 0:
        raise ValueError("Click rate must be greater than zero")
    if clicks_per_second > 100:
        logger.warning(f"High click rate detected ({clicks_per_second} cps). Hardware strain possible.")
    return float(clicks_per_second)
