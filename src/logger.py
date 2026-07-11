"""
Logger Module

This module configures the logger
for the Student–Job Matching System.

"""

# Import required libraries
import os
import logging
from datetime import datetime


def setup_logger():
    """
    Configure and return logger.
    """

    # Create logs directory
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)

    # Log file name
    log_file = os.path.join(
        log_dir,
        f"{datetime.now().strftime('%Y-%m-%d')}.log"
    )

    # Create logger
    logger = logging.getLogger("StudentJobMatching")

    # Avoid duplicate handlers
    if logger.hasHandlers():
        logger.handlers.clear()

    logger.setLevel(logging.INFO)

    # File handler
    file_handler = logging.FileHandler(log_file)

    # Console handler
    console_handler = logging.StreamHandler()

    # Log format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger