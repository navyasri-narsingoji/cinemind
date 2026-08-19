class CineMindError(Exception):
    """Base exception for the CineMind project."""


class DataError(CineMindError):
    """Raised for data-related errors."""


class RowParseError(DataError):
    """Raised when a CSV row cannot be parsed."""


class MissingFieldError(DataError):
    """Raised when a required field is missing."""


class InvalidTypeError(DataError):
    """Raised when a field has the wrong data type."""


class FutureDateError(DataError):
    """Raised when a timestamp is in the future."""


class DuplicateIDError(DataError):
    """Raised when a duplicate ID is found."""
