from datetime import UTC, datetime

from cinemind.exceptions import (
    FutureDateError,
    InvalidTypeError,
    MissingFieldError,
)
from cinemind.parser import parse_timestamp


def validate_rating_row(row: dict[str, str]) -> None:
    match row:
        case {
            "userId": _,
            "movieId": _,
            "rating": _,
            "timestamp": _,
        }:
            pass
        case _:
            raise MissingFieldError("Rating row is missing required fields.")

    required_fields = ["userId", "movieId", "rating", "timestamp"]

    for field in required_fields:
        if row[field].strip() == "":
            raise MissingFieldError(f"{field} is missing.")

    try:
        int(row["userId"])
    except ValueError as error:
        raise InvalidTypeError("userId must be an integer.") from error

    try:
        int(row["movieId"])
    except ValueError as error:
        raise InvalidTypeError("movieId must be an integer.") from error

    try:
        float(row["rating"])
    except ValueError as error:
        raise InvalidTypeError("rating must be a number.") from error

    try:
        timestamp = parse_timestamp(row["timestamp"])
    except ValueError as error:
        raise InvalidTypeError("timestamp is invalid.") from error

    if timestamp > datetime.now(UTC):
        raise FutureDateError("timestamp cannot be in the future.")
