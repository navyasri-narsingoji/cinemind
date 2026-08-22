import tracemalloc
from collections import Counter, defaultdict, deque
from pathlib import Path

from cinemind.hashmap import HashMap

from cinemind.loader import iter_movies, iter_ratings


def top_10_most_rated_movies(path: Path):
    movie_ids = (rating.movie_id for rating in iter_ratings(path))

    counts = Counter(movie_ids)

    return counts.most_common(10)


def mean_rating_per_genre(movie_path, ratings_path):
    movie_lookup = HashMap()

    for movie in iter_movies(movie_path):
        movie_lookup[movie.movie_id] = movie

    genre_stats = defaultdict(lambda: [0.0, 0])

    for rating in iter_ratings(ratings_path):
        movie = movie_lookup.get(rating.movie_id)

        if movie is None:
            continue

        for genre in movie.genres:
            genre_stats[genre][0] += rating.rating
            genre_stats[genre][1] += 1

    averages = {}

    for genre, (total, count) in genre_stats.items():
        averages[genre] = total / count

    return averages


def most_active_users(path: Path) -> list[tuple[int, int]]:
    user_ids = (rating.user_id for rating in iter_ratings(path))

    counts = Counter(user_ids)

    return counts.most_common(10)


# testing
if __name__ == "__main__":
    path = Path("data") / "ratings.csv"

    top_movies = top_10_most_rated_movies(path)

    print(top_movies)


if __name__ == "__main__":
    movie_path = Path("data") / "movies.csv"
    ratings_path = Path("data") / "ratings.csv"

    tracemalloc.start()

    print("Top 10 most-rated movies:")
    print(top_10_most_rated_movies(ratings_path))

    print("\nMost active users:")
    print(most_active_users(ratings_path))

    print("\nMean rating per genre:")
    averages = mean_rating_per_genre(movie_path, ratings_path)

    for genre, average in averages.items():
        print(f"{genre}: {average:.2f}")

    current, peak = tracemalloc.get_traced_memory()

    print(f"\nCurrent memory: {current / 1024 / 1024:.2f} MB")
    print(f"Peak memory: {peak / 1024 / 1024:.2f} MB")

    tracemalloc.stop()


def sliding_window(iterable, n):
    window = deque(maxlen=n)

    for item in iterable:
        window.append(item)

        if len(window) == n:
            yield tuple(window)
