class FlyInError(Exception):
    """Base exception for all FLY-IN application errors."""


class ValidationError(FlyInError):
    """Raised when input data fails validation."""


class DuplicateError(FlyInError):
    """Raised when duplicate data is detected."""
