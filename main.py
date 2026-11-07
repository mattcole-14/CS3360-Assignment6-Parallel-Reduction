"""CS3360 Assignment 6: Parallel array reduction."""

import multiprocessing as mp
import random

ARRAY_SIZE = 1_000_000
RANDOM_SEED = 3360


def reduce_chunk(chunk):
    """Return the minimum and maximum of one nonempty chunk."""
    return min(chunk), max(chunk)


def parallel_reduce(numbers, worker_count):
    """Divide the array among processes and combine their results."""
    if not numbers:
        raise ValueError("The input array must not be empty.")

    if not 1 <= worker_count <= len(numbers):
        raise ValueError("Worker count must be between 1 and array size.")

    # Integer boundaries cover every element, including any remainder.
    chunks = [
        numbers[
            i * len(numbers) // worker_count:
            (i + 1) * len(numbers) // worker_count
        ]
        for i in range(worker_count)
    ]

    with mp.Pool(processes=worker_count) as pool:
        partial_results = pool.map(reduce_chunk, chunks)

    # pool.map waits until every worker result is available.
    global_min = min(result[0] for result in partial_results)
    global_max = max(result[1] for result in partial_results)

    return global_min, global_max


def main():
    # A fixed seed makes the generated input reproducible.
    rng = random.Random(RANDOM_SEED)
    numbers = [
        rng.randint(-1_000_000, 1_000_000)
        for _ in range(ARRAY_SIZE)
    ]

    expected = reduce_chunk(numbers)

    print(f"Array size: {len(numbers):,}")
    print(f"Sequential minimum: {expected[0]}")
    print(f"Sequential maximum: {expected[1]}")
    print()

    for worker_count in (1, 2, 4, 8):
        result = parallel_reduce(numbers, worker_count)

        if result != expected:
            raise RuntimeError(
                f"Incorrect result with {worker_count} workers: {result}"
            )

        print(
            f"{worker_count} worker(s): "
            f"min = {result[0]}, max = {result[1]} | PASS"
        )


# Required for multiprocessing on Windows.
if __name__ == "__main__":
    mp.freeze_support()
    main()