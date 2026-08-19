import logging
from pathlib import Path

from cinemind.config import load_config
from cinemind.loader import load_movies, load_ratings, load_tags
from cinemind.writer import write_movies

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    config = load_config()

    logger.info("App Name: %s", config.app_name)
    logger.info("Version: %s", config.version)
    logger.info("Debug: %s", config.debug)

    movies = load_movies()

    write_movies(
        movies,
        "movies_copy.csv",
    )
    movies_copy = load_movies("movies_copy.csv")
    logger.info("Original movies: %d", len(movies))
    logger.info("Copied movies: %d", len(movies_copy))

    print(movies == movies_copy)

    ratings = load_ratings()

    tags = load_tags(Path("data") / "tags.csv")

    logger.info("Movies loaded: %d", len(movies))
    logger.info("Ratings loaded: %d", len(ratings))
    logger.info("Tags loaded: %d", len(tags))


if __name__ == "__main__":
    main()
