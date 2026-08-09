from datetime import UTC, datetime

from cinemind.models import Catalog, Genre, Movie, Rating, Tag, User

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

print(movie1)

rating = Rating(
    user_id=1,
    movie_id=1,
    rating=4.5,
    timestamp=datetime.now(UTC),
)

print(rating)

tag = Tag(
    user_id=1,
    movie_id=1,
    tag="Pixar",
    timestamp=datetime.now(UTC),
)

print(tag)

user = User(
    user_id=1,
)
print(user)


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


print(movie1 == movie2)
print(movie1 == movie3)

movies = {movie1, movie2, movie3}

print(movies)
print("Number of movies in set:", len(movies))

movies = {movie1}
print(movies)

print(movie1.decade)
print(movie3.decade)

row = {
    "movieId": "1",
    "title": "Toy Story (1995)",
    "genres": "Adventure|Animation|Comedy",
}

movie = Movie.from_csv_row(row)

print(movie)

catalog = Catalog(
    movies=[
        movie1,
        movie2,
        movie3,
    ]
)
print("Movies in catalog:")
for movie in catalog:
    print(movie.title)

print(catalog)
print(len(catalog))

print(catalog[0].title)
print(catalog[1].title)
print(catalog[2].title)


print("Checking membership:")

print(movie1 in catalog)
print(movie3 in catalog)

print("-----")

movie4 = Movie(
    movie_id=10,
    title="Avatar",
    year=2009,
    genres=(Genre.ACTION,),
)

print(movie4 in catalog)

print("------------")

print("Length of catalog:")
print(len(catalog))

print("\nFirst movie:")
print(catalog[0])

print("\nMovies in catalog:")

for movie in catalog:
    print(movie.title)

print("\nMembership test:")

print(movie1 in catalog)
print(movie3 in catalog)
