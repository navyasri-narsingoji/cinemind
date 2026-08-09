import sys
import tracemalloc
from dataclasses import dataclass


@dataclass
class MovieNormal:
    movie_id: int
    title: str


@dataclass(slots=True)
class MovieSlotted:
    movie_id: int
    title: str


normal = MovieNormal(1, "Toy Story")
slotted = MovieSlotted(1, "Toy Story")

print("Single object size")
print("Normal :", sys.getsizeof(normal), "bytes")
print("Slotted:", sys.getsizeof(slotted), "bytes")


tracemalloc.start()

normal_movies = [MovieNormal(i, f"Movie {i}") for i in range(10000)]

_, normal_peak = tracemalloc.get_traced_memory()

tracemalloc.stop()


tracemalloc.start()

slotted_movies = [MovieSlotted(i, f"Movie {i}") for i in range(10000)]

_, slotted_peak = tracemalloc.get_traced_memory()

tracemalloc.stop()


print("\nMemory used for 10,000 objects")
print("Normal :", normal_peak, "bytes")
print("Slotted:", slotted_peak, "bytes")
