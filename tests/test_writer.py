from pathlib import Path

from cinemind.models import Genre, Movie
from cinemind.writer import write_movies


def test_write_movies(tmp_path: Path):
    output_file = tmp_path / "movies.csv"

    movies = [
        Movie(
            movie_id=1,
            title="Toy Story",
            year=1995,
            genres=(Genre.ADVENTURE, Genre.ANIMATION),
        ),
        Movie(
            movie_id=2,
            title="Batman",
            year=None,
            genres=(Genre.ACTION,),
        ),
    ]

    write_movies(movies, str(output_file))

    content = output_file.read_text(encoding="utf-8")

    assert "movieId,title,genres" in content
    assert "1,Toy Story (1995),Adventure|Animation" in content
    assert "2,Batman,Action" in content
