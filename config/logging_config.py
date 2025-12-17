# config/logging_config.py

import logging
import sys

from config.settings import AppConfig


def setup_logging():
    """
    Sets up application-wide logging configuration.
    Designed to be called once during bootstrap.
    """

    logging.basicConfig(
        level=getattr(logging, AppConfig.LOG_LEVEL, logging.INFO),
        format=AppConfig.LOG_FORMAT,
        handlers=[
            logging.StreamHandler(sys.stdout)
        ]
    )

    # Reduce noise from third-party libraries
    logging.getLogger("asyncio").setLevel(logging.WARNING)
    logging.getLogger("websockets").setLevel(logging.WARNING)
    logging.getLogger("urllib3").setLevel(logging.WARNING)
