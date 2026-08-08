import csv
from pathlib import Path

from cinemind.models import Movie


def write_movies(
    movies: list[Movie],
    filename: str,
) -> None:
    path = Path(filename)

    with path.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.writer(file)

        writer.writerow(
            [
                "movieId",
                "title",
                "genres",
            ]
        )

        for movie in movies:
            title = movie.title

            if movie.year is not None:
                title = f"{movie.title} ({movie.year})"

            writer.writerow(
                [
                    movie.movie_id,
                    title,
                    "|".join(movie.genres),
                ]
            )
