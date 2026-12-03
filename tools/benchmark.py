
"""Local command-processing performance benchmark."""

import math

import statistics

import time

from dataclasses import dataclass

from config.settings import (
    BENCHMARK_ITERATIONS,
    PERFORMANCE_TARGET_MS,
)

from core.assistant import process_command

from core.session import Session


BENCHMARK_COMMANDS = (

    "hello",

    "date",

    "time",

    "calculate 25 * 4",

    "joke",

    "quote",

    "fact",

    "recommend",

    "perceptron 2 1 3",

    "neuron sigmoid 2 1 3",

    "logic xor 1 0",

    "network 1 1",

    "help calculator",

    "version",
)


@dataclass(frozen=True)
class BenchmarkResult:

    command: str

    iterations: int

    minimum_ms: float

    mean_ms: float

    median_ms: float

    p95_ms: float

    maximum_ms: float

    throughput: float


def benchmark_command(
    command: str,
    iterations: int = BENCHMARK_ITERATIONS,
) -> BenchmarkResult:

    if type(iterations) is not int or iterations <= 0:

        raise ValueError(
            "Iterations must be a positive integer."
        )

    session = Session(
        user_name="Benchmark"
    )

    timings = []

    # Warm up the command-processing path.

    for _ in range(5):

        response = process_command(
            command,
            session,
        )

        if not response.success:

            raise RuntimeError(
                f"Benchmark command failed: {command}"
            )

    for _ in range(iterations):

        start = time.perf_counter_ns()

        response = process_command(
            command,
            session,
        )

        end = time.perf_counter_ns()

        if not response.success:

            raise RuntimeError(
                f"Benchmark command failed: {command}"
            )

        elapsed_ms = (
            end - start
        ) / 1_000_000

        timings.append(elapsed_ms)

    ordered = sorted(timings)

    p95_index = (
        math.ceil(0.95 * len(ordered)) - 1
    )

    total_seconds = (
        sum(timings) / 1000
    )

    return BenchmarkResult(

        command=command,

        iterations=iterations,

        minimum_ms=min(timings),

        mean_ms=statistics.mean(timings),

        median_ms=statistics.median(timings),

        p95_ms=ordered[p95_index],

        maximum_ms=max(timings),

        throughput=(
            iterations / total_seconds
            if total_seconds > 0
            else 0.0
        ),
    )


def main() -> int:

    print("=" * 80)

    print("NEXORA AI - PERFORMANCE BENCHMARK")

    print("=" * 80)

    print(
        f"Iterations per command: "
        f"{BENCHMARK_ITERATIONS}"
    )

    print(
        f"P95 target: "
        f"{PERFORMANCE_TARGET_MS} ms\n"
    )

    print(
        f"{'Command':<28}"
        f"{'Mean(ms)':>12}"
        f"{'P95(ms)':>12}"
        f"{'Max(ms)':>12}"
        f"{'Status':>10}"
    )

    results = []

    for command in BENCHMARK_COMMANDS:

        result = benchmark_command(command)

        results.append(result)

        status = (

            "PASS"

            if result.p95_ms <= PERFORMANCE_TARGET_MS

            else "REVIEW"
        )

        print(
            f"{command:<28}"
            f"{result.mean_ms:>12.4f}"
            f"{result.p95_ms:>12.4f}"
            f"{result.maximum_ms:>12.4f}"
            f"{status:>10}"
        )

    total_iterations = sum(

        result.iterations

        for result in results
    )

    print(
        f"\nMeasured executions: "
        f"{total_iterations}"
    )

    print(
        f"Mean of command averages: "
        f"{statistics.mean(r.mean_ms for r in results):.4f} ms"
    )

    print(
        f"Worst command P95: "
        f"{max(r.p95_ms for r in results):.4f} ms"
    )

    healthy = all(

        result.p95_ms <= PERFORMANCE_TARGET_MS

        for result in results
    )

    print(
        "Performance status: "
        + ("PASS" if healthy else "REVIEW")
    )

    return 0 if healthy else 1


if __name__ == "__main__":

    raise SystemExit(main())
