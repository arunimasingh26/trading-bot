import logging
import os


LOG_DIR = "logs"
LOG_FILE = "trading.log"
LOG_PATH = os.path.join(LOG_DIR, LOG_FILE)


def setup_logging() -> None:
    """
    Configure application-wide logging.
    Creates log directory if it does not exist.
    """

    # Ensure logs directory exists
    os.makedirs(LOG_DIR, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[
            logging.FileHandler(LOG_PATH),
            logging.StreamHandler()  # Console output
        ]
    )
