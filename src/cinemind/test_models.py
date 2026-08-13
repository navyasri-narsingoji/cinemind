from datetime import UTC, datetime

from cinemind.models import Catalog, Genre, Movie, Rating, Tag, User

# -------------------------
# Create sample objects
# -------------------------

movie1 = Movie(
    movie_id=1,
    title="Toy Story",
    year=1995,
    genres=(
        Genre.ADVENTURE,
        Genre.ANIMATION,
        Genre.COMEDY,
    ),
)

movie2 = Movie(
    movie_id=1,
    title="Toy Story",
    year=1995,
    genres=(
        Genre.ADVENTURE,
        Genre.ANIMATION,
        Genre.COMEDY,
    ),
)

movie3 = Movie(
    movie_id=2,
    title="Finding Nemo",
    year=2003,
    genres=(
        Genre.ADVENTURE,
        Genre.ANIMATION,
    ),
)

rating = Rating(
    user_id=1,
    movie_id=1,
    rating=4.5,
    timestamp=datetime.now(UTC),
)

tag = Tag(
    user_id=1,
    movie_id=1,
    tag="Pixar",
    timestamp=datetime.now(UTC),
)

user = User(user_id=1)


# -------------------------
# Test __repr__
# -------------------------

print("=== __repr__ ===")
print(movie1)
print(rating)
print(tag)
print(user)


# -------------------------
# Test __eq__
# -------------------------

print("\n=== Equality ===")
print(movie1 == movie2)  # True
print(movie1 == movie3)  # False


# -------------------------
# Test __hash__
# -------------------------

print("\n=== Hashing ===")
movies = {movie1, movie2, movie3}

print(movies)
print("Number of movies in set:", len(movies))


# -------------------------
# Test @property
# -------------------------

print("\n=== decade property ===")
print(movie1.decade)
print(movie3.decade)


# -------------------------
# Test from_csv_row
# -------------------------

print("\n=== from_csv_row ===")

row = {
    "movieId": "1",
    "title": "Toy Story (1995)",
    "genres": "Adventure|Animation|Comedy",
}

movie = Movie.from_csv_row(row)

print(movie)


# -------------------------
# Test Catalog
# -------------------------

catalog = Catalog[Movie](
    items=[
        movie1,
        movie2,
        movie3,
    ]
)

print("\n=== Catalog Tests ===")

print("Length:")
print(len(catalog))

print("\nIndexing:")
print(catalog[0])
print(catalog[1])
print(catalog[2])

print("\nIteration:")
for movie in catalog:
    print(movie.title)

print("\nMembership:")
print(movie1 in catalog)
print(movie3 in catalog)

movie4 = Movie(
    movie_id=10,
    title="Avatar",
    year=2009,
    genres=(Genre.ACTION,),
)

print(movie4 in catalog)

rating1 = Rating(
    user_id=1,
    movie_id=1,
    rating=4.5,
    timestamp=datetime.now(UTC),
)

rating2 = Rating(
    user_id=2,
    movie_id=1,
    rating=5.0,
    timestamp=datetime.now(UTC),
)

rating_catalog = Catalog[Rating](
    items=[
        rating1,
        rating2,
    ]
)

print(len(rating_catalog))

user1 = User(user_id=1)
user2 = User(user_id=2)

user_catalog = Catalog[User](
    items=[
        user1,
        user2,
    ]
)

print(len(user_catalog))
