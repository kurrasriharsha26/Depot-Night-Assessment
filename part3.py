import csv
import sys
from graphlib import TopologicalSorter
from pathlib import Path

from part1 import load_tasks
from part2 import classify


def timing(tasks, duplicates):
    """Critical path method over the RUNNABLE tasks."""
    status = classify(tasks, duplicates)
    runnable = [t for t in tasks if status[t] == "RUNNABLE"]
    duration = {t: int(tasks[t]["duration_min"]) for t in runnable}
    deps = {t: set(tasks[t]["deps"]) for t in runnable}

    # An order in which every task comes after everything it depends on.
    order = list(TopologicalSorter(deps).static_order())

    # Forward pass: start as soon as the last dependency finishes.
    start, finish = {}, {}
    for t in order:
        start[t] = max((finish[d] for d in deps[t]), default=0)
        finish[t] = start[t] + duration[t]
    end = max(finish.values(), default=0)

    # Backward pass: finish before any dependent has to start.
    latest_finish = {t: end for t in order}
    for t in reversed(order):
        latest_start = latest_finish[t] - duration[t]
        for d in deps[t]:
            latest_finish[d] = min(latest_finish[d], latest_start)

    rows = []
    for t in runnable:
        slack = latest_finish[t] - finish[t]
        rows.append([t, start[t], finish[t], slack, int(slack == 0)])
    return rows


def main(data_dir, out_dir):
    tasks, duplicates = load_tasks(Path(data_dir) / "tasks.csv")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "part3_timing.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["task_id", "earliest_start", "earliest_finish", "slack", "critical"])
        writer.writerows(timing(tasks, duplicates))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])