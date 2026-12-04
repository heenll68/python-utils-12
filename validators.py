from typing import Union, Tuple

def validate_coordinates(x: int, y: int) -> bool:
    """Verify that click coordinates are non-negative integers."""
    return isinstance(x, int) and isinstance(y, int) and x >= 0 and y >= 0

def validate_interval(interval: float) -> bool:
    """Check that the click interval is a positive non-zero value."""
    return isinstance(interval, (int, float)) and interval > 0

def validate_button(button: str) -> bool:
    """Validate mouse button identifier strings."""
    valid_buttons = {'left', 'right', 'middle'}
    return isinstance(button, str) and button.lower() in valid_buttons

def format_click_data(x: int, y: int, interval: float) -> Tuple[int, int, float]:
    """Return sanitized coordinate and timing configuration."""
    if not validate_coordinates(x, y):
        raise ValueError("Invalid coordinates provided.")
    if not validate_interval(interval):
        raise ValueError("Invalid interval provided.")
    return (int(x), int(y), float(interval))