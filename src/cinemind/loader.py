import csv
import logging
from collections.abc import Iterator
from pathlib import Path

from cinemind.models import Movie, Rating, Tag
from cinemind.parser import (
    clean_title,
    extract_year,
    parse_genres,
    parse_timestamp,
)
from cinemind.report import write_malformed_report

logger = logging.getLogger(__name__)


def iter_movies(path: Path) -> Iterator[Movie]:
    logger.info("Loading movies.csv")

    malformed = []

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                movie = Movie(
                    movie_id=int(row["movieId"]),
                    title=clean_title(row["title"]),
                    year=extract_year(row["title"]),
                    genres=parse_genres(row["genres"]),
                )

                yield movie

            except ValueError:
                malformed.append(
                    {
                        "file": "movies.csv",
                        "row": reader.line_num,
                        "reason": "Invalid movie id",
                        "data": row,
                    }
                )

    logger.info("Malformed movie rows: %d", len(malformed))
    write_malformed_report(malformed)


def iter_ratings(path: Path) -> Iterator[Rating]:
    logger.info("Loading ratings.csv")

    malformed = []

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                rating = Rating(
                    user_id=int(row["userId"]),
                    movie_id=int(row["movieId"]),
                    rating=float(row["rating"]),
                    timestamp=parse_timestamp(row["timestamp"]),
                )

                yield rating

            except ValueError:
                malformed.append(row)

    logger.info("Malformed rating rows: %d", len(malformed))


def load_tags(path: str | Path = "data/tags.csv") -> list[Tag]:
    logger.info("Loading tags.csv")
    tags = []
    malformed = []

    file_path = Path(path)

    with file_path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                tag = Tag(
                    user_id=int(row["userId"]),
                    movie_id=int(row["movieId"]),
                    tag=row["tag"],
                    timestamp=parse_timestamp(row["timestamp"]),
                )

                tags.append(tag)

            except ValueError:
                malformed.append(row)

    logger.info("Loaded %d tags", len(tags))
    logger.info("Malformed tag rows: %d", len(malformed))
    return tags


def load_movies(filename: str = "data/movies.csv") -> list[Movie]:
    """Load all movies into a list."""
    return list(iter_movies(Path(filename)))


def load_ratings(filename: str = "data/ratings.csv") -> list[Rating]:
    """Load all ratings into a list."""
    return list(iter_ratings(Path(filename)))
