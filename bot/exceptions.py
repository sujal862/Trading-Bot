class TradingBotException(Exception):
    """Base exception for trading bot."""
    pass

class ValidationError(TradingBotException):
    """Raised when input validation fails."""
    pass

class APIError(TradingBotException):
    """Raised when Binance API returns an error."""
    pass
