"""
Centralized logging configuration for the project.

"""

import logging


def get_logger(name: str) -> logging.Logger:
    """
    Create and configure a logger instance.

    """

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    return logging.getLogger(name)