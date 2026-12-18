import time
import random
import functools
import logging

# Configure logger for network operations
logger = logging.getLogger("autoclicker.network")

def with_retry(max_tries=3, initial_wait=1.0, backoff=2.0):
    """
    Decorator that implements exponential backoff for network-related tasks.
    Useful for checking updates or syncing click profiles to the cloud.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            tries = 0
            current_wait = initial_wait
            
            while tries < max_tries:
                try:
                    return func(*args, **kwargs)
                except (IOError, ConnectionError, TimeoutError) as e:
                    tries += 1
                    if tries == max_tries:
                        logger.error("max retry attempts reached for %s", func.__name__)
                        raise e
                    
                    # Add slight jitter to avoid synchronized retry storms
                    jitter = random.uniform(0, 0.5)
                    sleep_duration = current_wait + jitter
                    
                    logger.warning(
                        "attempt %d failed for %s: %s. retrying in %.2fs",
                        tries, func.__name__, e, sleep_duration
                    )
                    
                    time.sleep(sleep_duration)
                    current_wait *= backoff
            return None
        return wrapper
    return decorator