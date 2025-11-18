import sys
from loguru import logger as _logger


def setup_logging():
    _logger.remove()

    _logger.add(
        sys.stderr,
        format="<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
        "<level>{level}</level> | "
        "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
        "<level>{message}</level>",
        colorize=True,
        level="INFO",
    )

    _logger.add(
        "logs/app.log",
        rotation="10 MB",
        retention="10 days",
        compression="zip",
        level="DEBUG",
        encoding="utf-8",
    )

    return _logger


logger = setup_logging()
