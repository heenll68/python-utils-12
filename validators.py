from typing import Union, Tuple

def validate_coordinates(x: int, y: int) -> bool:
    """Verify that screen coordinates are non-negative integers."""
    return isinstance(x, int) and isinstance(y, int) and x >= 0 and y >= 0

def validate_interval(interval: float) -> bool:
    """Ensure click interval is a positive floating point number."""
    return isinstance(interval, (int, float)) and interval > 0

def validate_button(button: str) -> bool:
    """Validate mouse button input strings."""
    valid_buttons: Tuple[str, ...] = ('left', 'right', 'middle')
    return button.lower() in valid_buttons

def sanitize_input(value: Union[int, float, str]) -> Union[int, float, str]:
    """Clean and normalize configuration input values."""
    if isinstance(value, str):
        return value.strip().lower()
    return value