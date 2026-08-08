import re
from datetime import UTC, datetime


def extract_year(title: str) -> int | None:
    match = re.search(r"\((\d{4})\)$", title)

    if match:
        return int(match.group(1))

    return None


def clean_title(title: str) -> str:
    return re.sub(r"\s*\(\d{4}\)$", "", title)


def parse_genres(genres: str) -> list[str]:
    if not genres:
        return []

    return genres.split("|")


def parse_timestamp(timestamp: str) -> datetime:
    seconds = int(timestamp)

    return datetime.fromtimestamp(
        seconds,
        tz=UTC,
    )
