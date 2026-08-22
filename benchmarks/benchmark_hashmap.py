import random
import time

from cinemind.hashmap import HashMap


def benchmark(size):
    hm = HashMap()
    d = {}

    for i in range(size):
        hm[i] = i
        d[i] = i

    keys = [random.randint(0, size - 1) for _ in range(10000)]

    start = time.perf_counter()

    for key in keys:
        hm[key]

    hashmap_time = time.perf_counter() - start

    start = time.perf_counter()

    for key in keys:
        d[key]

    dict_time = time.perf_counter() - start

    return hashmap_time, dict_time


for size in [1000, 10000, 100000]:
    hashmap_time, dict_time = benchmark(size)

    print(f"{size:,} items:")
    print(f"  HashMap: {hashmap_time:.6f} s")
    print(f"  dict:    {dict_time:.6f} s")
