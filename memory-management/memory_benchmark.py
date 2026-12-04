
import gc
import tracemalloc
from time import perf_counter


def using_list(size):
    numbers = [i * i for i in range(size)]
    return sum(numbers)


def using_generator(size):
    numbers = (i * i for i in range(size))
    return sum(numbers)


def benchmark(function, size):
    gc.collect()
    tracemalloc.start()

    try:
        start = perf_counter()

        result = function(size)

        elapsed = perf_counter() - start

        _, peak = tracemalloc.get_traced_memory()

    finally:
        tracemalloc.stop()

    return {
        "result": result,
        "time": elapsed,
        "peak_memory_mb": peak / (1024 ** 2),
    }


def main():
    sizes = [10_000, 100_000, 1_000_000]

    for size in sizes:
        print(f"\nDataset: {size:,} elements")
        print("-" * 45)

        list_result = benchmark(using_list, size)
        generator_result = benchmark(using_generator, size)

        assert (
            list_result["result"]
            == generator_result["result"]
        )

        for name, result in [
            ("List", list_result),
            ("Generator", generator_result),
        ]:
            print(
                f"{name:<12} "
                f"Time: {result['time']:.6f}s | "
                f"Memory: {result['peak_memory_mb']:.4f} MB"
            )

        memory_saved = (
            1
            - generator_result["peak_memory_mb"]
            / list_result["peak_memory_mb"]
        ) * 100

        print(f"Memory reduction: {memory_saved:.2f}%")


if __name__ == "__main__":
    main()
