import logging
import sys

def get_logger(name: str = "fb_bypass") -> logging.Logger:
    logger = logging.getLogger(name)
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        ch = logging.StreamHandler(sys.stdout)
        ch.setFormatter(
            logging.Formatter("[%(levelname)s] %(asctime)s - %(message)s")
        )
        logger.addHandler(ch)
    return logger
