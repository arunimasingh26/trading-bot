import os
from dotenv import load_dotenv

from .exceptions import ConfigurationError


# Load environment variables from .env
load_dotenv()


class Settings:
    """
    Application configuration settings.
    Loads and validates environment variables.
    """

    BINANCE_API_KEY: str | None = os.getenv("BINANCE_API_KEY")
    BINANCE_SECRET_KEY: str | None = os.getenv("BINANCE_SECRET_KEY")

    BASE_URL: str = "https://testnet.binancefuture.com"
    REQUEST_TIMEOUT: int = 10  # seconds

    @classmethod
    def validate(cls) -> None:
        """
        Validate required configuration values.
        Raises ConfigurationError if invalid.
        """
        if not cls.BINANCE_API_KEY:
            raise ConfigurationError("Missing BINANCE_API_KEY in environment.")

        if not cls.BINANCE_SECRET_KEY:
            raise ConfigurationError("Missing BINANCE_SECRET_KEY in environment.")
