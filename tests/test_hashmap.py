import random

import pytest

from cinemind.hashmap import HashMap


def test_insert():
    hm = HashMap()

    hm[1] = "Toy Story"

    assert hm[1] == "Toy Story"


def test_insert_many_items():
    hm = HashMap()

    for i in range(10):
        hm[i] = f"Movie {i}"

    for i in range(10):
        assert hm[i] == f"Movie {i}"


def test_overwrite_existing_key():
    hm = HashMap()

    hm[1] = "Toy Story"
    hm[1] = "Avatar"

    assert hm[1] == "Avatar"


def test_overwrite_does_not_increase_length():
    hm = HashMap()

    hm[1] = "Toy Story"
    hm[1] = "Avatar"

    assert len(hm) == 1


def test_delete():
    hm = HashMap()

    hm[1] = "Toy Story"

    del hm[1]

    assert len(hm) == 0


def test_delete_removes_key():
    hm = HashMap()

    hm[1] = "Toy Story"

    del hm[1]

    with pytest.raises(KeyError):
        hm[1]


def test_missing_key_raises_key_error():
    hm = HashMap()

    with pytest.raises(KeyError):
        hm[999]


def test_len():
    hm = HashMap()

    assert len(hm) == 0

    hm[1] = "A"
    hm[2] = "B"

    assert len(hm) == 2

    del hm[1]

    assert len(hm) == 1


def test_iteration():
    hm = HashMap()

    hm[1] = "A"
    hm[2] = "B"
    hm[3] = "C"

    keys = set(hm)

    assert keys == {1, 2, 3}


def test_collisions():
    hm = HashMap()

    hm[1] = "Movie 1"
    hm[9] = "Movie 9"

    assert hm[1] == "Movie 1"
    assert hm[9] == "Movie 9"


def test_collision_after_delete():
    hm = HashMap()

    hm[1] = "Movie 1"
    hm[9] = "Movie 9"

    del hm[1]

    assert hm[9] == "Movie 9"


def test_resize():
    hm = HashMap()

    for i in range(20):
        hm[i] = f"Movie {i}"

    assert hm.capacity > 8
    assert len(hm) == 20

    for i in range(20):
        assert hm[i] == f"Movie {i}"


def test_randomized_operations():
    hm = HashMap()
    d = {}

    for _ in range(10000):
        op = random.choice(["set", "get", "delete"])
        key = random.randint(0, 100)

        if op == "set":
            value = random.randint(0, 1000)

            hm[key] = value
            d[key] = value

        elif op == "get":
            assert hm.get(key) == d.get(key)

        elif op == "delete":
            hm.pop(key, None)
            d.pop(key, None)
