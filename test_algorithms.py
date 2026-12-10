"""Check that every algorithm gives the right answer.

Run with:  python -m pytest
"""

import random

from algorithms import SORTING_ALGORITHMS, binary_search, linear_search


def test_sorts_match_python_sorted():
    random.seed(1)
    for name, sort in SORTING_ALGORITHMS.items():
        for size in [0, 1, 2, 10, 200]:
            data = [random.randint(0, 50) for _ in range(size)]   # includes duplicates
            assert sort(data) == sorted(data), name


def test_sorts_handle_sorted_and_reversed_input():
    for name, sort in SORTING_ALGORITHMS.items():
        assert sort(list(range(100))) == list(range(100)), name
        assert sort(list(range(100, 0, -1))) == list(range(1, 101)), name


def test_sorts_do_not_change_the_input():
    data = [5, 3, 9, 1]
    for sort in SORTING_ALGORITHMS.values():
        sort(data)
        assert data == [5, 3, 9, 1]


def test_searches_find_every_number():
    data = list(range(0, 1000, 5))
    for position, value in enumerate(data):
        assert linear_search(data, value) == position
        assert binary_search(data, value) == position


def test_searches_return_minus_one_when_missing():
    data = list(range(0, 1000, 5))
    assert linear_search(data, 7) == -1
    assert binary_search(data, 7) == -1
    assert binary_search([], 7) == -1
