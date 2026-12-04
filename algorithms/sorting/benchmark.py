
import random
from time import perf_counter
from statistics import median

from sorting import (
    bubble_sort,
    insertion_sort,
    merge_sort,
    quick_sort,
)


def benchmark(function, data, runs=3):
    expected = sorted(data)
    timings = []

    for _ in range(runs):
        start = perf_counter()
        result = function(data)
        elapsed = perf_counter() - start

        assert result == expected, "Incorrect sorting result"
        timings.append(elapsed)

    return median(timings) * 1000


def main():
    random.seed(42)

    algorithms = {
        "Bubble Sort": bubble_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort,
        "Quick Sort": quick_sort,
        "Python Timsort": sorted,
    }

    for size in [100, 1000, 5000]:
        data = [
            random.randint(0, 100000)
            for _ in range(size)
        ]

        print(f"\nDataset size: {size:,}")
        print("-" * 40)

        for name, function in algorithms.items():
            elapsed = benchmark(function, data)
            print(f"{name:<20} {elapsed:>10.4f} ms")


if __name__ == "__main__":
    main()
