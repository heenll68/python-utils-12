import logging
import os
from datetime import datetime

def setup_clicker_logger(log_dir: str = 'logs') -> logging.Logger:
    """Configures file-based logging for autoclicker sessions."""
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    log_file = os.path.join(log_dir, f'clicker_{timestamp}.log')

    logger = logging.getLogger('autoclicker')
    logger.setLevel(logging.INFO)

    formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    return logger

def log_click_event(logger: logging.Logger, x: int, y: int, button: str) -> None:
    """Records specific mouse click coordinates to the logger."""
    logger.info(f'Click performed at ({x}, {y}) using {button} button')