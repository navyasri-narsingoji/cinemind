from pathlib import Path

from cinemind.loader import (
    iter_movies,
    iter_ratings,
    load_movies,
    load_ratings,
    load_tags,
)


def test_iter_movies_valid(tmp_path: Path):
    file = tmp_path / "movies.csv"

    file.write_text("movieId,title,genres\n1,Toy Story (1995),Adventure|Animation\n")

    movies = list(iter_movies(file))

    assert len(movies) == 1
    assert movies[0].movie_id == 1
    assert movies[0].year == 1995


def test_iter_movies_malformed(tmp_path: Path):
    file = tmp_path / "movies.csv"

    file.write_text("movieId,title,genres\nabc,Toy Story (1995),Adventure|Animation\n")

    movies = list(iter_movies(file))

    assert movies == []


def test_iter_ratings_valid(tmp_path: Path):
    file = tmp_path / "ratings.csv"

    file.write_text("userId,movieId,rating,timestamp\n1,10,4.5,964982703\n")

    ratings = list(iter_ratings(file))

    assert len(ratings) == 1
    assert ratings[0].user_id == 1
    assert ratings[0].movie_id == 10
    assert ratings[0].rating == 4.5


def test_iter_ratings_invalid(tmp_path: Path):
    file = tmp_path / "ratings.csv"

    file.write_text("userId,movieId,rating,timestamp\nabc,10,4.5,964982703\n")

    ratings = list(iter_ratings(file))

    assert ratings == []


def test_load_movies(tmp_path: Path):
    file = tmp_path / "movies.csv"

    file.write_text(
        "movieId,title,genres\n"
        "1,Toy Story (1995),Adventure|Animation\n"
        "2,Jumanji (1995),Adventure|Children\n"
    )

    movies = load_movies(str(file))

    assert len(movies) == 2
    assert movies[0].movie_id == 1
    assert movies[1].movie_id == 2


def test_load_ratings(tmp_path: Path):
    file = tmp_path / "ratings.csv"

    file.write_text(
        "userId,movieId,rating,timestamp\n1,10,4.5,964982703\n2,20,3.0,964982703\n"
    )

    ratings = load_ratings(str(file))

    assert len(ratings) == 2
    assert ratings[0].user_id == 1
    assert ratings[1].user_id == 2


def test_load_tags():
    tags = load_tags()

    assert len(tags) > 0
    assert isinstance(tags[0].tag, str)


def test_load_tags_malformed(tmp_path: Path):
    file = tmp_path / "tags.csv"

    file.write_text("userId,movieId,tag,timestamp\nabc,10,great movie,964982703\n")

    tags = load_tags(str(file))

    assert tags == []
