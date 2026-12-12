from typing import Any, Tuple, Optional


def validate_coordinates(x: int, y: int) -> Tuple[int, int]:
    """Validate screen coordinate values.

    Args:
        x (int): Horizontal screen coordinate.
        y (int): Vertical screen coordinate.

    Returns:
        Tuple[int, int]: The validated coordinates.

    Raises:
        ValueError: If coordinates are negative.
    """
    if x < 0 or y < 0:
        raise ValueError(f"Coordinates must be non-negative, got ({x}, {y})")
    return x, y


def validate_delay(delay: float) -> float:
    """Validate click delay or interval.

    Args:
        delay (float): Delay in seconds.

    Returns:
        float: The validated delay.

    Raises:
        ValueError: If delay is negative.
    """
    if delay < 0:
        raise ValueError(f"Delay cannot be negative, got {delay}")
    return delay


def validate_clicks(clicks: int) -> int:
    """Validate number of click repetitions.

    Args:
        clicks (int): Number of clicks.

    Returns:
        int: The validated click count.

    Raises:
        ValueError: If click count is less than one.
    """
    if clicks < 1:
        raise ValueError(f"Click count must be at least 1, got {clicks}")
    return clicks


def validate_button(button: str) -> str:
    """Validate mouse button identifier.

    Args:
        button (str): Button name ('left', 'right', 'middle').

    Returns:
        str: The validated lowercase button name.

    Raises:
        ValueError: If button type is not recognized.
    """
    valid_buttons = {"left", "right", "middle"}
    button_lower = button.lower()
    if button_lower not in valid_buttons:
        raise ValueError(f"Invalid button '{button}'. Must be one of {valid_buttons}")
    return button_lower
