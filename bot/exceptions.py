class ConfigurationError(Exception):
    """Raised when required configuration is missing or invalid."""
    pass


class ValidationError(Exception):
    """Raised when user input validation fails."""
    pass


class ExchangeAPIError(Exception):
    """Raised when the exchange API returns an error."""
    pass
