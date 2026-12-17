import logging

logger = logging.getLogger("python-utils-12")

class ConfigurationError(ValueError):
    """Raised when configuration validation fails."""
    pass

class Config:
    def __init__(self, interval: float, clicks: int, button: str):
        self.interval = self._validate_interval(interval)
        self.clicks = self._validate_clicks(clicks)
        self.button = self._validate_button(button)

    def _validate_interval(self, value: float) -> float:
        try:
            val = float(value)
        except (TypeError, ValueError):
            raise ConfigurationError(f"Interval must be a number, got {type(value).__name__}")
        
        if val < 0.01:
            raise ConfigurationError("Interval must be at least 0.01 seconds")
        return val

    def _validate_clicks(self, value: int) -> int:
        try:
            val = int(value)
        except (TypeError, ValueError):
            raise ConfigurationError(f"Clicks must be an integer, got {type(value).__name__}")
            
        if val < -1:
            raise ConfigurationError("Clicks must be -1 (infinite) or a positive integer")
        return val

    def _validate_button(self, value: str) -> str:
        valid_buttons = {"left", "right", "middle"}
        if not isinstance(value, str) or value.lower() not in valid_buttons:
            raise ConfigurationError(f"Button must be one of {valid_buttons}, got {value}")
        return value.lower()

    def to_dict(self) -> dict:
        return {
            "interval": self.interval,
            "clicks": self.clicks,
            "button": self.button
        }
