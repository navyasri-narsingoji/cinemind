from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class Genre(Enum):
    ACTION = "Action"
    ADVENTURE = "Adventure"
    ANIMATION = "Animation"
    COMEDY = "Comedy"
    DRAMA = "Drama"


@dataclass(frozen=True)
class Movie:
    movie_id: int
    title: str
    year: int | None
    genres: tuple[Genre, ...]

    @property
    def decade(self) -> int | None:
        if self.year is None:
            return None

        return (self.year // 10) * 10

    @classmethod
    def from_csv_row(cls, row: dict) -> Movie:
        movie_id = int(row["movieId"])
        title = row["title"]

        genre_strings = row["genres"].split("|")
        genres = tuple(Genre(genre) for genre in genre_strings)

        year = None

        return cls(
            movie_id=movie_id,
            title=title,
            year=year,
            genres=genres,
        )


@dataclass(frozen=True)
class Rating:
    user_id: int
    movie_id: int
    rating: float
    timestamp: datetime


@dataclass(frozen=True)
class User:
    user_id: int


@dataclass(frozen=True)
class Tag:
    user_id: int
    movie_id: int
    tag: str
    timestamp: datetime


@dataclass
class Catalog:
    movies: list[Movie]

    def __len__(self) -> int:
        return len(self.movies)

    def __iter__(self):
        return iter(self.movies)

    def __getitem__(self, index: int) -> Movie:
        return self.movies[index]

    def __contains__(self, movie: Movie) -> bool:
        return movie in self.movies
