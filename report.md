# CS3360 Assignment 6: DAG Scheduling and Parallel Reduction

**Name:** Matt Cole  
**Course:** CS3360

## Part 1: Multiprocessor DAG Scheduling and Theoretical Bounds

### 1. Total Work

The total work is the sum of all seven node execution costs:

C₁ = 3 + 4 + 6 + 5 + 3 + 4 + 2 = 27 ms

Therefore, C₁ = 27 ms.

### 2. Root-to-Sink Paths and Critical Path

| Path | Calculation | Duration |
| --- | --- | ---: |
| v1 → v2 → v5 → v7 | 3 + 4 + 3 + 2 | 12 ms |
| v1 → v3 → v5 → v7 | 3 + 6 + 3 + 2 | 14 ms |
| v1 → v3 → v6 → v7 | 3 + 6 + 4 + 2 | 15 ms |
| v1 → v4 → v6 → v7 | 3 + 5 + 4 + 2 | 14 ms |

The critical path is v1 → v3 → v6 → v7.

L₁ = 15 ms

### 3. Deadline Feasibility

The deadline is D₁ = 15 ms.

L₁ ≤ D₁ becomes 15 ≤ 15, so the necessary condition holds
with equality.

Dependencies force the nodes on any path to execute sequentially.
Additional cores cannot shorten that path below its total execution
cost. Therefore, if L₁ > D₁, meeting the deadline would be impossible
regardless of the number of cores.

Passing this condition alone does not guarantee feasibility on a
particular number of cores. Here, the critical path leaves no slack
for execution overhead or delays.

### 4. High-Workload Classification and Dedicated Cores

C₁ / D₁ = 27 / 15 = 1.8

Since 1.8 > 1, this is a high-workload task.

The specified federated scheduling formula is:

m₁ = ceil((C₁ − L₁) / (D₁ − L₁))

Substituting the values gives:

m₁ = ceil((27 − 15) / (15 − 15))
   = ceil(12 / 0)

The expression is undefined because the denominator is zero.
Consequently, this formula does not provide a finite core allocation
for the supplied task parameters.

This does not mean the DAG requires infinitely many cores.
An ideal schedule on three dedicated cores meets the deadline:

| Core | Execution schedule |
| --- | --- |
| 1 | v1: 0–3 ms; v3: 3–9 ms; v6: 9–13 ms; v7: 13–15 ms |
| 2 | v2: 3–7 ms; v5: 9–12 ms |
| 3 | v4: 3–8 ms |

All dependencies are satisfied, and the final node finishes at 15 ms.

Two cores cannot meet the deadline: after v1 completes at 3 ms,
only 12 ms remain. To finish v7 by 15 ms, v6 must finish by 13 ms
and start by 9 ms. Therefore, v3 must execute continuously from
3–9 ms, and v4 must also finish by 9 ms. This leaves at most
1 ms of processing time for v2 before 9 ms. Its remaining work,
followed by v5, then needs at least 6 ms, so v5 cannot finish by
13 ms as required.

Thus, three cores are sufficient and necessary under the ideal
execution model, although the supplied formula is undefined.

Dedicated cores prevent unrelated tasks from competing for those
cores' execution time. Shared caches, memory bandwidth, and other
hardware resources can still introduce interference. Real execution
also includes scheduling, synchronization, communication, and
process or thread management overhead.

### 5. Amdahl's Law with a 20% Serial Fraction

The serial fraction is S = 0.20.

Speedup(N) = 1 / (0.20 + 0.80 / N)

Because the formula in Section 4 does not produce a finite m₁,
there is no numerical N = m₁ result from that formula.
Using the independently established feasible allocation N = 3:

Speedup(3) = 1 / (0.20 + 0.80 / 3)
           ≈ 2.143×

As the number of cores approaches infinity:

Speedup(∞) = 1 / 0.20 = 5×

Therefore, the theoretical speedup is approximately 2.143× with
three cores and approaches a maximum of 5× with unlimited cores.

The assumed 20% serial fraction is a separate Amdahl model.
It is not derived from the DAG's execution costs and dependencies.

## Part 2: Parallel Programming and Synchronization

### 6. Implementation

The program uses Python multiprocessing to find the minimum and
maximum of 1,000,000 random integers. A fixed random seed of 3360
makes the input reproducible.

The array is divided into approximately equal chunks. Each worker
process computes its chunk's minimum and maximum. The parent
process combines these partial results into the global minimum
and maximum.

Pool.map waits for the partial results before the final reduction.
Workers do not update a shared minimum or maximum, so the program
does not require a lock protecting a shared accumulator.

The implementation uses processes rather than threads, as permitted
by the assignment.

### 7. Benchmark Method

The experiment ran on Windows 11 using Python 3.14.4.
The system reported 12 logical CPUs.

Each configuration received one untimed warm-up followed by five
timed trials. Configuration order rotated between trials.
The table reports the median execution time for each configuration.

Timing includes array splitting, process creation, data transfer,
worker computation, final reduction, and pool cleanup. Input
generation and correctness comparisons are excluded.

Every timed result matched the sequential reference result:

- Minimum: -999995
- Maximum: 1000000

All 20 timed correctness checks passed.

The baseline uses the same multiprocessing pipeline with one
worker process. Therefore, measured speedup compares configurations
of this pipeline; it does not measure improvement over a direct
sequential min/max computation.

### 8. Comparative Benchmark Results

Measured speedup:

S(T) = median time with 1 worker / median time with T workers

Theoretical Amdahl speedup, assuming a 5% serial fraction:

A(T) = 1 / (0.05 + 0.95 / T)

Parallel efficiency:

E(T) = S(T) / T × 100%

| Workers (processes) | Median execution time (ms) | Measured speedup | Theoretical Amdahl speedup (S = 5%) | Parallel efficiency |
| --- | ---: | ---: | ---: | ---: |
| 1 | 189.302 | 1.000× | 1.000× | 100.00% |
| 2 | 174.086 | 1.087× | 1.905× | 54.37% |
| 4 | 184.874 | 1.024× | 3.478× | 25.60% |
| 8 | 215.194 | 0.880× | 5.926× | 11.00% |

### 9. Measured Versus Theoretical Speedup

Two workers produced the lowest median execution time.
Four workers provided only a small improvement over the one-worker
baseline. Eight workers were slower than the baseline.

At four workers, measured speedup was 1.024× compared with the
theoretical prediction of 3.478×. At eight workers, measured speedup
was 0.880× compared with the prediction of 5.926×.

The theoretical curve assumes a fixed 5% serial fraction and does
not explicitly model the additional costs of creating more workers
and distributing data. The experiment does not establish that the
actual serial fraction is 5%.

### 10. Overheads and Diminishing Returns

Creating worker processes and transferring chunks introduce costs
in addition to the reduction itself. Python serializes the chunks
for transfer to workers, and array slicing creates additional lists.
Collecting results and cleaning up the process pool also take time.

As the worker count increases, each worker receives less useful
computation, while process management and communication costs remain.
These costs can outweigh the benefit of parallel execution for
this workload.

Chunks differ in size by at most one element, so the partitioning
provides approximately equal amounts of work. Operating-system
scheduling and differences in worker startup can still affect
completion times.

Memory bandwidth and cache behavior may also affect performance.
However, this experiment does not measure those effects separately.
Workers do not repeatedly modify a shared accumulator, so
cache-line bouncing on such an accumulator is not a supported
explanation for these results.

### 11. Limitations

The results describe one machine, one input size, and five trials
per configuration. Background activity and system conditions may
affect the measurements.

The benchmark measures the complete multiprocessing operation.
It does not isolate computation time, process startup, data
transfer, or synchronization costs.

The theoretical serial fractions of 20% in Part 1 and 5% in Part 2
are supplied assumptions for different models. Neither fraction
was estimated from the measured execution times.

### 12. Conclusion

The DAG contains 27 ms of total work and a 15 ms critical path,
which equals its deadline. The supplied federated allocation formula
is undefined for these values, but an ideal three-core schedule
demonstrates that the deadline can be met.

The parallel reduction returned correct results in every timed
trial. Two workers performed best in this experiment, while eight
workers were slower than one. The results demonstrate that adding
workers does not guarantee better performance when process
management and communication costs are significant.

## Execution Instructions

Requirements: Python 3; no third-party packages are required
for the reduction benchmark.

Run:

    py main.py

The program prints the benchmark table and writes
benchmark_results.md containing the summary and raw measurements.

### Amdahl Speedup Curves

![Amdahl speedup curves](amdahl_curves.png)

The left panel uses the Part 1 serial fraction of 20%.
The marked three-core allocation comes from the feasible DAG
schedule, since the supplied allocation formula is undefined.

The right panel compares the Part 2 prediction, using a 5%
serial fraction, with speedups calculated from the recorded
median benchmark times. The curves represent separate models.