"""CS3360 Assignment 6: Parallel array reduction."""

import multiprocessing as mp
import random
import platform
import statistics
import time
from pathlib import Path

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
    rng = random.Random(RANDOM_SEED)
    numbers = [
        rng.randint(-1_000_000, 1_000_000)
        for _ in range(ARRAY_SIZE)
    ]
    expected = reduce_chunk(numbers)

    worker_counts = (1, 2, 4, 8)
    trials = 5
    serial_fraction = 0.05
    results = []

    print(f"Array size: {len(numbers):,}")
    print(f"Python: {platform.python_version()}")
    print(f"System: {platform.system()} {platform.release()}")
    print(f"Logical CPUs: {mp.cpu_count()}")
    print(f"Trials per configuration: {trials}")
    print("Timing includes splitting, process startup, transfer, and reduction.")
    print()

    for worker_count in worker_counts:
        # Untimed warm-up and correctness check.
        if parallel_reduce(numbers, worker_count) != expected:
            raise RuntimeError("Warm-up correctness check failed.")

    timings = {workers: [] for workers in worker_counts}

    # Rotate configuration order to reduce consistent ordering bias.
    for trial in range(trials):
        offset = trial % len(worker_counts)
        order = worker_counts[offset:] + worker_counts[:offset]

        for worker_count in order:
            start = time.perf_counter()
            result = parallel_reduce(numbers, worker_count)
            elapsed_ms = (time.perf_counter() - start) * 1000

            if result != expected:
                raise RuntimeError(
                    f"Correctness check failed for {worker_count} workers."
                )

            timings[worker_count].append(elapsed_ms)
            print(
                f"Trial {trial + 1}/{trials}, "
                f"{worker_count} worker(s): {elapsed_ms:.3f} ms | PASS"
            )

    baseline_ms = statistics.median(timings[1])

    for worker_count in worker_counts:
        median_ms = statistics.median(timings[worker_count])
        speedup = baseline_ms / median_ms
        theoretical = 1 / (
            serial_fraction + (1 - serial_fraction) / worker_count
        )
        efficiency = speedup / worker_count * 100

        results.append(
            f"| {worker_count} | {median_ms:.3f} | {speedup:.3f}x "
            f"| {theoretical:.3f}x | {efficiency:.2f}% |"
        )

    table = "\n".join([
        "| Workers (processes) | Median time (ms) | Measured speedup "
        "| Amdahl speedup (S = 5%) | Parallel efficiency |",
        "| --- | ---: | ---: | ---: | ---: |",
        *results,
    ])

    raw_rows = [
        f"| {workers} | {trial_number} | {elapsed:.3f} |"
        for workers in worker_counts
        for trial_number, elapsed in enumerate(timings[workers], start=1)
    ]

    report = "\n".join([
        "# Parallel Array Reduction Benchmark",
        "",
        f"- Array size: {ARRAY_SIZE:,} integers",
        f"- Random seed: {RANDOM_SEED}",
        f"- Python: {platform.python_version()}",
        f"- System: {platform.system()} {platform.release()}",
        f"- Logical CPUs: {mp.cpu_count()}",
        f"- Trials per configuration: {trials}",
        "- Summary statistic: median execution time",
        "- Baseline: the same reduction pipeline with one worker process",
        "- Timing includes array splitting, process creation, data transfer,",
        "  worker computation, final reduction, and pool cleanup.",
        "- Input generation and correctness comparisons are excluded.",
        "- Each configuration receives one untimed warm-up.",
        "- Configuration order rotates between trials.",
        "- Every result is checked against the sequential minimum and maximum.",
        "- S = 5% is the assignment's theoretical assumption, not a measured value.",
        "",
        "## Benchmark Summary",
        "",
        table,
        "",
        "Measured speedup = one-worker median / T-worker median.",
        "",
        "Parallel efficiency = measured speedup / T × 100%.",
        "",
        "## Raw Measurements",
        "",
        "| Workers | Trial | Time (ms) |",
        "| --- | ---: | ---: |",
        *raw_rows,
        "",
    ])

    output_path = Path(__file__).resolve().parent / "benchmark_results.md"
    output_path.write_text(report, encoding="utf-8")

    print()
    print(table)
    print(f"\nResults saved to: {output_path}")




# Required for multiprocessing on Windows.
if __name__ == "__main__":
    mp.freeze_support()
    main()