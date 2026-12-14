
import logging
import os
from logging.handlers import RotatingFileHandler


def setup_logger():

    log_directory = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "core",
        "voice",
        "features",
        "data",
        "logs"
    )

    os.makedirs(log_directory, exist_ok=True)

    log_file = os.path.join(
        log_directory,
        "aura.log"
    )

    logger = logging.getLogger("AURA")
    logger.setLevel(logging.INFO)

    if not logger.handlers:

        handler = RotatingFileHandler(
            log_file,
            maxBytes=1_000_000,
            backupCount=3,
            encoding="utf-8"
        )

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s"
        )

        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


logger = setup_logger()
