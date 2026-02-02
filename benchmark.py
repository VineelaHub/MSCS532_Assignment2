from __future__ import annotations
import time
import tracemalloc
import random
from typing import Callable, List, Tuple
from sorting_algorithms import merge_sort, quick_sort

def generate_data(n: int, kind: str) -> List[int]:
    if kind == "random":
        return [random.randint(0, n) for _ in range(n)]
    if kind == "sorted":
        return list(range(n))
    if kind == "reversed":
        return list(range(n, 0, -1))
    raise ValueError("kind must be: sorted, reversed, random")

def measure(fn: Callable[[List[int]], object], data: List[int]) -> Tuple[float, int]:
    """
    Returns:
      - execution time in milliseconds
      - peak memory in KB during execution
    """
    tracemalloc.start()
    start = time.perf_counter()

    fn(data)

    end = time.perf_counter()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    ms = (end - start) * 1000.0
    peak_kb = int(peak / 1024)
    return ms, peak_kb

def run_benchmarks(sizes=(1000, 5000, 10000), kinds=("sorted", "reversed", "random"), trials=5):
    results = []
    for n in sizes:
        for kind in kinds:
            for algo_name in ("merge_sort", "quick_sort"):
                times = []
                peaks = []
                for _ in range(trials):
                    base = generate_data(n, kind)

                    if algo_name == "merge_sort":
                        # merge_sort returns new list; keep input unchanged
                        ms, pk = measure(lambda x: merge_sort(x), base)
                    else:
                        # quick_sort is in-place; use a copy each trial
                        arr_copy = base.copy()
                        ms, pk = measure(lambda x: quick_sort(x), arr_copy)

                    times.append(ms)
                    peaks.append(pk)

                avg_time = sum(times) / len(times)
                avg_peak = sum(peaks) / len(peaks)

                results.append({
                    "n": n,
                    "dataset": kind,
                    "algorithm": algo_name,
                    "avg_time_ms": round(avg_time, 3),
                    "avg_peak_kb": int(round(avg_peak))
                })
    return results

if __name__ == "__main__":
    results = run_benchmarks()
    # displaying as a simple table-like output
    print("n\tdataset\talgorithm\tavg_time_ms\tavg_peak_kb")
    for r in results:
        print(f"{r['n']}\t{r['dataset']}\t{r['algorithm']}\t{r['avg_time_ms']}\t{r['avg_peak_kb']}")
