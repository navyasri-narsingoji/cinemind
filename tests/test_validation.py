from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

from cinemind.exceptions import (
    FutureDateError,
    InvalidTypeError,
    MissingFieldError,
)
from cinemind.report import (
    write_error_report,
    write_malformed_report,
)
from cinemind.validation import validate_rating_row


@pytest.fixture
def sample_row():
    return {
        "userId": "1",
        "movieId": "10",
        "rating": "4.5",
        "timestamp": "964982703",
    }


def test_valid_row(sample_row):
    validate_rating_row(sample_row)


def test_missing_field(sample_row):
    del sample_row["timestamp"]

    with pytest.raises(MissingFieldError):
        validate_rating_row(sample_row)


@pytest.mark.parametrize(
    "field,value",
    [
        ("userId", "abc"),
        ("movieId", "abc"),
        ("rating", "five"),
    ],
)
def test_invalid_types(sample_row, field, value):
    sample_row[field] = value

    with pytest.raises(InvalidTypeError):
        validate_rating_row(sample_row)


def test_future_timestamp(sample_row):
    future = datetime.now(UTC) + timedelta(days=1)
    sample_row["timestamp"] = str(int(future.timestamp()))

    with pytest.raises(FutureDateError):
        validate_rating_row(sample_row)


def test_error_report(tmp_path):
    error_file = tmp_path / "errors.txt"

    row = {
        "userId": "1",
        "movieId": "abc",
        "rating": "4.5",
        "timestamp": "964982703",
    }

    error = Exception("movieId must be an integer.")

    write_error_report(
        filename=str(error_file),
        row_number=1,
        row=row,
        error=error,
    )

    content = error_file.read_text()

    assert "Row 1" in content
    assert "movieId must be an integer." in content
    assert "'movieId': 'abc'" in content


def test_write_malformed_report():
    malformed_rows = [
        {
            "file": "ratings.csv",
            "row": 5,
            "reason": "Invalid movieId",
            "data": {
                "userId": "1",
                "movieId": "abc",
                "rating": "4.0",
                "timestamp": "964982703",
            },
        }
    ]

    write_malformed_report(malformed_rows)

    report_path = Path("reports") / "malformed_rows.txt"

    assert report_path.exists()

    content = report_path.read_text(encoding="utf-8")

    assert "ratings.csv" in content
    assert "Row: 5" in content
    assert "Invalid movieId" in content
    assert "'movieId': 'abc'" in content
