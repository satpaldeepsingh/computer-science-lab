
from array import array
from time import perf_counter
from statistics import median


def row_major(data, rows, cols):
    total = 0

    for row in range(rows):
        offset = row * cols

        for col in range(cols):
            total += data[offset + col]

    return total


def column_major(data, rows, cols):
    total = 0

    for col in range(cols):
        for row in range(rows):
            total += data[row * cols + col]

    return total


def benchmark(function, data, rows, cols, runs=5):
    timings = []
    result = None

    for _ in range(runs):
        start = perf_counter()

        result = function(data, rows, cols)

        timings.append(perf_counter() - start)

    return result, median(timings)


def main():
    rows = 2048
    cols = 2048

    data = array(
        "i",
        (i % 100 for i in range(rows * cols))
    )

    row_result, row_time = benchmark(
        row_major, data, rows, cols
    )

    col_result, col_time = benchmark(
        column_major, data, rows, cols
    )

    assert row_result == col_result

    print("Memory Locality Experiment")
    print("-" * 40)
    print(f"Matrix: {rows} x {cols}")
    print(f"Row-major:    {row_time:.6f}s")
    print(f"Column-major: {col_time:.6f}s")
    print(f"Time ratio:   {col_time / row_time:.2f}x")


if __name__ == "__main__":
    main()
