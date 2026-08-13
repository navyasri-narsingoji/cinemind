from pathlib import Path

from cinemind.loader import iter_ratings

path = Path("data") / "ratings.csv"

ratings = iter_ratings(path)

print(ratings)

for rating in ratings:
    print(rating)
