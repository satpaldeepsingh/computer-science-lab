
import os
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter


def compute(task):
    start, end = task

    total = 0

    for number in range(start, end):
        total += number * number

    return total


def create_tasks(size, workers):
    chunk_size = (size + workers - 1) // workers

    return [
        (start, min(start + chunk_size, size))
        for start in range(0, size, chunk_size)
    ]


def sequential(tasks):
    return sum(compute(task) for task in tasks)


def parallel(tasks, workers):
    with ProcessPoolExecutor(
        max_workers=workers
    ) as executor:
        return sum(executor.map(compute, tasks))


def main():
    size = 20_000_000
    workers = min(os.cpu_count() or 1, 8)

    tasks = create_tasks(size, workers)

    start = perf_counter()
    sequential_result = sequential(tasks)
    sequential_time = perf_counter() - start

    start = perf_counter()
    parallel_result = parallel(tasks, workers)
    parallel_time = perf_counter() - start

    assert sequential_result == parallel_result

    speedup = sequential_time / parallel_time
    efficiency = speedup / workers * 100

    print("Parallel Computing Benchmark")
    print("-" * 40)
    print(f"Workload:   {size:,} operations")
    print(f"Workers:    {workers}")
    print(f"Sequential: {sequential_time:.4f}s")
    print(f"Parallel:   {parallel_time:.4f}s")
    print(f"Speedup:    {speedup:.2f}x")
    print(f"Efficiency: {efficiency:.2f}%")


if __name__ == "__main__":
    main()
