import re
from typing import Any, Union

def validate_interval(value: Any) -> float:
    """Ensures click interval is a valid positive float."""
    try:
        float_val = float(value)
        if float_val <= 0:
            raise ValueError("Interval must be greater than zero.")
        return float_val
    except (ValueError, TypeError):
        raise ValueError(f"Invalid interval format: {value}")

def validate_coordinates(x: Any, y: Any) -> tuple[int, int]:
    """Verifies screen coordinates are valid integers."""
    try:
        return int(x), int(y)
    except (ValueError, TypeError):
        raise ValueError(f"Coordinates must be integers, got ({x}, {y})")

def validate_hotkey(key: str) -> str:
    """Validates hotkey string pattern for trigger registration."""
    if not re.match(r"^[a-z0-9\+\-]{1,10}$", str(key).lower()):
        raise ValueError(f"Invalid hotkey pattern: {key}")
    return str(key).lower()

def validate_iteration_count(count: Any) -> int:
    """Confirms iteration count is a non-negative integer."""
    try:
        int_val = int(count)
        if int_val < 0:
            raise ValueError("Count cannot be negative.")
        return int_val
    except (ValueError, TypeError):
        raise ValueError(f"Invalid count value: {count}")