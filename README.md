# CS3360 Assignment 6: Parallel Reduction

DAG scheduling analysis, Amdahl’s Law curves, and Python
multiprocessing benchmarks for minimum/maximum array reduction.

## Files

- main.py — reduction implementation and benchmark runner
- benchmark_results.md — benchmark summary and raw measurements
- plot_speedup.py — generates Amdahl speedup curves
- amdahl_curves.png — curves embedded in the report
- amdahl_curves.pdf — standalone curves
- report.md — complete Markdown report
- report.pdf — complete PDF report

## Requirements

- Python 3
- Matplotlib for generating plots

Install the plotting dependency:

    py -m pip install matplotlib

## Run the Benchmark

    py main.py

The program processes 1,000,000 reproducible random integers using
1, 2, 4, and 8 worker processes. Each configuration receives an
untimed warm-up and five timed trials. Every result is checked
against a sequential reference.

The program writes benchmark_results.md. Timing includes process
startup, array splitting, data transfer, computation, and cleanup.

## Generate the Curves

    py plot_speedup.py

The plotting script uses the recorded median times from the
original benchmark run. If benchmarks are rerun, update those
values and the report table before regenerating the plots.

## Report

The report includes DAG calculations, deadline feasibility,
dedicated-core analysis, Amdahl curves, benchmark results,
and discussion of overheads and limitations.

The supplied core-allocation formula is undefined because
the critical-path length equals the deadline. The report
provides an ideal three-core schedule separately.# CS3360 Assignment 6: Parallel Reduction

DAG scheduling analysis, Amdahl’s Law curves, and Python
multiprocessing benchmarks for minimum/maximum array reduction.

## Files

- main.py — reduction implementation and benchmark runner
- benchmark_results.md — benchmark summary and raw measurements
- plot_speedup.py — generates Amdahl speedup curves
- amdahl_curves.png — curves embedded in the report
- amdahl_curves.pdf — standalone curves
- report.md — complete Markdown report
- report.pdf — complete PDF report

## Requirements

- Python 3
- Matplotlib for generating plots

Install the plotting dependency:

    py -m pip install matplotlib

## Run the Benchmark

    py main.py

The program processes 1,000,000 reproducible random integers using
1, 2, 4, and 8 worker processes. Each configuration receives an
untimed warm-up and five timed trials. Every result is checked
against a sequential reference.

The program writes benchmark_results.md. Timing includes process
startup, array splitting, data transfer, computation, and cleanup.

## Generate the Curves

    py plot_speedup.py

The plotting script uses the recorded median times from the
original benchmark run. If benchmarks are rerun, update those
values and the report table before regenerating the plots.

## Report

The report includes DAG calculations, deadline feasibility,
dedicated-core analysis, Amdahl curves, benchmark results,
and discussion of overheads and limitations.

The supplied core-allocation formula is undefined because
the critical-path length equals the deadline. The report
provides an ideal three-core schedule separately.