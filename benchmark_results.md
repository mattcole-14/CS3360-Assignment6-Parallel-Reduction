# Parallel Array Reduction Benchmark

- Array size: 1,000,000 integers
- Random seed: 3360
- Python: 3.14.4
- System: Windows 11
- Logical CPUs: 12
- Trials per configuration: 5
- Summary statistic: median execution time
- Baseline: the same reduction pipeline with one worker process
- Timing includes array splitting, process creation, data transfer,
  worker computation, final reduction, and pool cleanup.
- Input generation and correctness comparisons are excluded.
- Each configuration receives one untimed warm-up.
- Configuration order rotates between trials.
- Every result is checked against the sequential minimum and maximum.
- S = 5% is the assignment's theoretical assumption, not a measured value.

## Benchmark Summary

| Workers (processes) | Median time (ms) | Measured speedup | Amdahl speedup (S = 5%) | Parallel efficiency |
| --- | ---: | ---: | ---: | ---: |
| 1 | 189.302 | 1.000x | 1.000x | 100.00% |
| 2 | 174.086 | 1.087x | 1.905x | 54.37% |
| 4 | 184.874 | 1.024x | 3.478x | 25.60% |
| 8 | 215.194 | 0.880x | 5.926x | 11.00% |

Measured speedup = one-worker median / T-worker median.

Parallel efficiency = measured speedup / T × 100%.

## Raw Measurements

| Workers | Trial | Time (ms) |
| --- | ---: | ---: |
| 1 | 1 | 189.302 |
| 1 | 2 | 194.863 |
| 1 | 3 | 189.549 |
| 1 | 4 | 181.554 |
| 1 | 5 | 177.785 |
| 2 | 1 | 174.086 |
| 2 | 2 | 181.577 |
| 2 | 3 | 169.608 |
| 2 | 4 | 173.681 |
| 2 | 5 | 180.208 |
| 4 | 1 | 192.513 |
| 4 | 2 | 177.201 |
| 4 | 3 | 185.386 |
| 4 | 4 | 177.344 |
| 4 | 5 | 184.874 |
| 8 | 1 | 253.734 |
| 8 | 2 | 215.194 |
| 8 | 3 | 202.931 |
| 8 | 4 | 210.414 |
| 8 | 5 | 225.047 |
