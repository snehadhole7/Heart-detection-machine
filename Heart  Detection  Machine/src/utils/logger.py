"""
Logger utility module
"""
import logging
import logging.handlers
from pathlib import Path
from src.config.config import CONFIG

def setup_logger(name, log_file=None, level=None):
    """
    Setup logger with both file and console handlers
    
    Args:
        name (str): Logger name
        log_file (str, optional): Log file path
        level (str, optional): Logging level
    
    Returns:
        logging.Logger: Configured logger
    """
    if level is None:
        level = getattr(logging, CONFIG.LOG_LEVEL)
    
    if log_file is None:
        log_file = CONFIG.LOG_FILE
    
    # Create logger
    logger = logging.getLogger(name)
    logger.setLevel(level)
    
    # Create formatters
    formatter = logging.Formatter(CONFIG.LOG_FORMAT)
    
    # Create console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # Create file handler
    try:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
        file_handler = logging.handlers.RotatingFileHandler(
            log_file, maxBytes=10485760, backupCount=5
        )
        file_handler.setLevel(level)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    except Exception as e:
        logger.warning(f"Could not setup file handler: {e}")
    
    return logger


# Create module logger
logger = setup_logger(__name__)
