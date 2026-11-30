class AutoclickerError(Exception):
    """Base exception for the autoclicker module."""
    pass

class ClickExecutionError(AutoclickerError):
    """Raised when low-level click injection fails."""
    pass

class PerformanceThresholdExceeded(AutoclickerError):
    """Raised when timing jitter exceeds defined limits."""
    pass

class ConfigurationValidationError(AutoclickerError):
    """Raised when user settings are incompatible."""
    pass

# Pre-instantiated exceptions for performance
# Reduces overhead in high-frequency loops
ERR_CLICK_FAILED = ClickExecutionError("Hardware click failure")
ERR_TIMING_JITTER = PerformanceThresholdExceeded("Timing jitter limit hit")

def raise_if_critical(condition: bool, error: Exception) -> None:
    """Raises exception without object allocation overhead."""
    if condition:
        raise error