
import random
from time import perf_counter


def validate_matrices(a, b):
    if not a or not b or not a[0] or not b[0]:
        raise ValueError("Matrices cannot be empty")

    if any(len(row) != len(a[0]) for row in a):
        raise ValueError("Invalid matrix A")

    if any(len(row) != len(b[0]) for row in b):
        raise ValueError("Invalid matrix B")

    if len(a[0]) != len(b):
        raise ValueError("Incompatible dimensions")


def matrix_multiply(a, b):
    validate_matrices(a, b)

    rows = len(a)
    cols = len(b[0])
    shared = len(b)

    result = [
        [0] * cols for _ in range(rows)
    ]

    for i in range(rows):
        for j in range(cols):
            for k in range(shared):
                result[i][j] += a[i][k] * b[k][j]

    return result


def optimized_multiply(a, b):
    validate_matrices(a, b)

    rows = len(a)
    cols = len(b[0])
    shared = len(b)

    result = [
        [0] * cols for _ in range(rows)
    ]

    for i in range(rows):
        for k in range(shared):
            value = a[i][k]

            for j in range(cols):
                result[i][j] += value * b[k][j]

    return result


def generate_matrix(rows, cols):
    return [
        [random.randint(0, 10) for _ in range(cols)]
        for _ in range(rows)
    ]


def benchmark(function, a, b):
    start = perf_counter()
    result = function(a, b)

    return result, perf_counter() - start


def main():
    random.seed(42)

    assert matrix_multiply(
        [[1, 2], [3, 4]],
        [[5, 6], [7, 8]]
    ) == [[19, 22], [43, 50]]

    for size in [32, 64, 128]:
        a = generate_matrix(size, size)
        b = generate_matrix(size, size)

        result1, time1 = benchmark(
            matrix_multiply, a, b
        )

        result2, time2 = benchmark(
            optimized_multiply, a, b
        )

        assert result1 == result2

        print(f"\nMatrix size: {size} x {size}")
        print(f"Standard:  {time1:.6f}s")
        print(f"Reordered: {time2:.6f}s")
        print(f"Speedup:   {time1 / time2:.2f}x")


if __name__ == "__main__":
    main()
