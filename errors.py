class FlyInError(Exception):
    """Base exception for all FLY-IN application errors."""


class ValidationError(FlyInError):
    """Raised when input data fails validation."""


class DuplicateError(FlyInError):
    """Raised when duplicate data is detected."""


class ConnectionError(FlyInError):
    """Raised when connection data issues."""


class DataError(FlyInError):
    """Raised in data issues."""
