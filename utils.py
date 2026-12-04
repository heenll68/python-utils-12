import time
import logging
import functools
from typing import Callable, Any, Type, Tuple

logger = logging.getLogger(__name__)


def retry_network_op(
    max_retries: int = 3,
    backoff_factor: float = 1.5,
    exceptions: Tuple[Type[Exception], ...] = (ConnectionError, TimeoutError, OSError),
) -> Callable:
    """
    Decorator that retries network operations with exponential backoff.
    Designed for autoclicker remote config syncs and update checks.
    """
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            delay = 1.0
            for attempt in range(1, max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as exc:
                    if attempt == max_retries:
                        logger.error(
                            f"Network operation '{func.__name__}' failed after {max_retries} attempts: {exc}"
                        )
                        raise
                    
                    logger.warning(
                        f"Attempt {attempt}/{max_retries} for '{func.__name__}' failed ({exc}). Retrying in {delay:.1f}s..."
                    )
                    time.sleep(delay)
                    delay *= backoff_factor
        return wrapper
    return decorator


@retry_network_op(max_retries=3, backoff_factor=2.0)
def fetch_remote_config(url: str, timeout: float = 5.0) -> str:
    """Fetch remote autoclicker configuration or preset data."""
    import urllib.request
    
    req = urllib.request.Request(url, headers={"User-Agent": "AutoClicker-Utils/1.2"})
    with urllib.request.urlopen(req, timeout=timeout) as response:
        return response.read().decode("utf-8")
