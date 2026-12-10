"""Run the benchmark and save the results.

Usage:
    python benchmark.py            full run, sizes up to 1,000,000
    python benchmark.py --quick    small run, sizes up to 10,000
"""

import csv
import random
import sys
import time

from algorithms import SORTING_ALGORITHMS, binary_search, linear_search
from charts import draw_charts

FULL_SIZES = [1_000, 10_000, 100_000, 1_000_000]
QUICK_SIZES = [1_000, 5_000, 10_000]
ORDERS = ["random", "sorted", "reversed"]
SLOW_SORTS = ["Bubble Sort", "Insertion Sort"]
SLOW_SORT_LIMIT = 10_000      # these two take hours above this size
SEARCH_QUERIES = 100          # how many numbers we look up per size
SEED = 2026


def make_data(size, order):
    """Create `size` different numbers in random, sorted or reversed order."""
    random.seed(SEED)
    numbers = random.sample(range(size * 10), size)
    if order == "sorted":
        numbers.sort()
    elif order == "reversed":
        numbers.sort(reverse=True)
    return numbers


def seconds_to_run(function, *args):
    """Return how many seconds one call of function(*args) takes."""
    start = time.perf_counter()
    function(*args)
    return time.perf_counter() - start


def run_sorting(sizes):
    """Time every sorting algorithm on every size and input order."""
    rows = []
    for size in sizes:
        runs = 3 if size <= 10_000 else 1       # repeat small tests for accuracy
        for order in ORDERS:
            data = make_data(size, order)
            for name, sort in SORTING_ALGORITHMS.items():
                if name in SLOW_SORTS and size > SLOW_SORT_LIMIT:
                    continue
                if sort(data) != sorted(data):
                    raise RuntimeError(f"{name} gave a wrong answer")
                average = sum(seconds_to_run(sort, data) for _ in range(runs)) / runs
                rows.append([name, order, size, round(average, 6)])
                print(f"{name:15} {order:9} n={size:<8} {average:.4f} s")
    return rows


def run_searching(sizes):
    """Time linear and binary search on sorted data of every size."""
    rows = []
    for size in sizes:
        data = make_data(size, "sorted")
        random.seed(SEED)
        targets = random.sample(data, SEARCH_QUERIES)
        for name, search in [("Linear Search", linear_search),
                             ("Binary Search", binary_search)]:
            start = time.perf_counter()
            for target in targets:
                search(data, target)
            microseconds = (time.perf_counter() - start) / SEARCH_QUERIES * 1_000_000
            rows.append([name, size, round(microseconds, 3)])
            print(f"{name:15} n={size:<8} {microseconds:.2f} microseconds per search")
    return rows


def save_csv(path, header, rows):
    with open(path, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    sizes = QUICK_SIZES if "--quick" in sys.argv else FULL_SIZES
    print("Sorting")
    sort_rows = run_sorting(sizes)
    print("\nSearching")
    search_rows = run_searching(sizes)

    save_csv("results/sorting_results.csv",
             ["algorithm", "input_order", "size", "seconds"], sort_rows)
    save_csv("results/search_results.csv",
             ["algorithm", "size", "microseconds_per_search"], search_rows)
    draw_charts()
    print("\nSaved CSV files and charts in the results folder.")


if __name__ == "__main__":
    main()
