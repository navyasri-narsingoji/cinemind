from dataclasses import dataclass
from datetime import datetime


@dataclass
class Movie:
    movie_id: int
    title: str
    year: int | None
    genres: list[str]


@dataclass
class Rating:
    user_id: int
    movie_id: int
    rating: float
    timestamp: datetime


@dataclass
class Tag:
    user_id: int
    movie_id: int
    tag: str
    timestamp: datetime
