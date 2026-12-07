import sys

# Mouse action constants
MOUSE_LEFT = 'left'
MOUSE_RIGHT = 'right'
MOUSE_MIDDLE = 'middle'

# Timing and bounds constants
DEFAULT_INTERVAL = 0.1  # seconds
MIN_INTERVAL = 0.001
MAX_INTERVAL = 60.0

# Key constants for hotkeys
HOTKEY_STOP = 'f9'
HOTKEY_START = 'f8'

# OS-specific identifiers
IS_WINDOWS = sys.platform == 'win32'
IS_MAC = sys.platform == 'darwin'
IS_LINUX = sys.platform.startswith('linux')

# Default click patterns
SINGLE_CLICK = 1
DOUBLE_CLICK = 2

# Error and exit codes
ERR_INVALID_CONFIG = 100
ERR_PERMISSION_DENIED = 101

def get_version():
    """Return application version string."""
    return "1.2.0"

def is_platform_supported():
    """Check if current OS is supported by the engine."""
    return IS_WINDOWS or IS_MAC or IS_LINUX