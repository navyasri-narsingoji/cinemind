import csv
import logging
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


def load_movies(filename: str = "data/movies.csv") -> list[Movie]:
    logger.info("Loading movies.csv")
    movies = []
    malformed = []

    path = Path(filename)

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

                movies.append(movie)

            except ValueError:
                malformed.append(
                    {
                        "file": "movies.csv",
                        "row": reader.line_num,
                        "reason": "Invalid movie id",
                        "data": row,
                    }
                )

    logger.info("Loaded %d movies", len(movies))
    logger.info("Malformed movie rows: %d", len(malformed))
    write_malformed_report(malformed)
    return movies


def load_ratings() -> list[Rating]:
    logger.info("Loading ratings.csv")

    ratings = []
    malformed = []

    path = Path("data") / "ratings.csv"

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

                ratings.append(rating)

            except ValueError:
                malformed.append(row)

    logger.info("Loaded %d ratings", len(ratings))
    logger.info("Malformed rating rows: %d", len(malformed))

    return ratings


def load_tags() -> list[Tag]:
    logger.info("Loading tags.csv")
    tags = []
    malformed = []

    path = Path("data") / "tags.csv"

    with path.open(newline="", encoding="utf-8") as file:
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
