import logging
from logging.handlers import RotatingFileHandler
import os

def setup_logger(name: str = 'autoclicker', log_file: str = 'app.log'):
    """
    Configures a rotating file logger for the autoclicker process.
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent duplicate handlers if setup is called multiple times
    if logger.hasHandlers():
        return logger

    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Rotating file handler: 1MB per file, keep 3 backups
    handler = RotatingFileHandler(
        log_file, 
        maxBytes=1*1024*1024, 
        backupCount=3
    )
    handler.setFormatter(formatter)
    logger.addHandler(handler)

    # Console output for debugging
    console = logging.StreamHandler()
    console.setFormatter(formatter)
    logger.addHandler(console)

    return logger