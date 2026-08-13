from collections import Counter, defaultdict
from pathlib import Path

from cinemind.analytics import (
    mean_rating_per_genre,
    most_active_users,
    sliding_window,
    top_10_most_rated_movies,
)
from cinemind.loader import iter_movies, iter_ratings


def naive_top_10_movies(path: Path) -> list[tuple[int, int]]:
    """Naive implementation that loads all ratings into memory."""

    ratings = list(iter_ratings(path))

    counts: Counter[int] = Counter()

    for rating in ratings:
        counts[rating.movie_id] += 1

    return counts.most_common(10)


def naive_most_active_users(path: Path) -> list[tuple[int, int]]:
    """Naive implementation that loads all ratings into memory."""

    ratings = list(iter_ratings(path))

    counts: Counter[int] = Counter()

    for rating in ratings:
        counts[rating.user_id] += 1

    return counts.most_common(10)


def naive_mean_rating_per_genre(
    movie_path: Path,
    ratings_path: Path,
) -> dict:
    """Naive implementation that loads movies and ratings into memory."""

    movies = list(iter_movies(movie_path))
    ratings = list(iter_ratings(ratings_path))

    movie_lookup = {movie.movie_id: movie for movie in movies}

    genre_stats: defaultdict = defaultdict(lambda: [0.0, 0])

    for rating in ratings:
        movie = movie_lookup.get(rating.movie_id)

        if movie is None:
            continue

        for genre in movie.genres:
            genre_stats[genre][0] += rating.rating
            genre_stats[genre][1] += 1

    averages: dict = {}

    for genre, (total, count) in genre_stats.items():
        averages[genre] = total / count

    return averages


def test_top_10_most_rated_movies():
    ratings_path = Path("data") / "ratings.csv"

    assert top_10_most_rated_movies(ratings_path) == naive_top_10_movies(ratings_path)


def test_most_active_users():
    ratings_path = Path("data") / "ratings.csv"

    assert most_active_users(ratings_path) == naive_most_active_users(ratings_path)


def test_mean_rating_per_genre():
    movie_path = Path("data") / "movies.csv"
    ratings_path = Path("data") / "ratings.csv"

    assert mean_rating_per_genre(
        movie_path, ratings_path
    ) == naive_mean_rating_per_genre(
        movie_path,
        ratings_path,
    )


def test_sliding_window():
    numbers = [1, 2, 3, 4, 5]

    result = list(sliding_window(numbers, 3))

    assert result == [
        (1, 2, 3),
        (2, 3, 4),
        (3, 4, 5),
    ]
