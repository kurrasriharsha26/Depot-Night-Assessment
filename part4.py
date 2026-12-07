import bisect
import csv
import heapq
import random
import sys
import time
from graphlib import TopologicalSorter
from pathlib import Path

from part1 import load_tasks
from part2 import classify

ITERATIONS = 2000
SEED = 1
TIME_BUDGET = 30.0  # seconds of random search per scenario; keeps the whole run well under 5 minutes


def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def chain_lengths(duration, deps):
    """Longest chain of work from each task to the end, including itself."""
    tail = dict(duration)
    for t in reversed(list(TopologicalSorter(deps).static_order())):
        for d in deps[t]:
            tail[d] = max(tail[d], duration[d] + tail[t])
    return tail


def earliest_slot(busy, ready, length, limit):
    """Earliest start >= ready in one bay, using gaps; None if it cannot end by limit."""
    start = ready
    for begin, end in busy:  # sorted and non-overlapping
        if start + length <= begin:
            break
        start = max(start, end)
    if limit is not None and start + length > limit:
        return None
    return start


def build(priority, duration, deps, needs, bays, closed):
    """Repeatedly place the highest priority task whose dependencies are placed."""
    waiting = {t: len(deps[t]) for t in duration}
    dependents = {t: [] for t in duration}
    for t in duration:
        for d in deps[t]:
            dependents[d].append(t)
    ready = [(-priority[t], t) for t in duration if waiting[t] == 0]
    heapq.heapify(ready)
    busy = {b: [] for b in bays}
    finish, plan = {}, {}
    while ready:
        task = heapq.heappop(ready)[1]
        after = max((finish[d] for d in deps[task]), default=0)
        options = []
        for bay, kind in bays.items():
            if kind == needs[task]:
                start = earliest_slot(busy[bay], after, duration[task], closed.get(bay))
                if start is not None:
                    options.append((start, bay))
        if not options:
            raise ValueError(f"no bay can take {task}")
        start, bay = min(options, key=lambda o: o[0])
        finish[task] = start + duration[task]
        bisect.insort(busy[bay], (start, finish[task]))
        plan[task] = (bay, start)
        for nxt in dependents[task]:
            waiting[nxt] -= 1
            if waiting[nxt] == 0:
                heapq.heappush(ready, (-priority[nxt], nxt))
    return plan, max(finish.values(), default=0)


def lower_bound(duration, needs, bays, closed, chains):
    """No plan can finish before this: the longest chain, or a bay type running out of capacity."""
    bound = max(chains.values(), default=0)
    for kind in set(needs.values()):
        work = sum(duration[t] for t in duration if needs[t] == kind)
        members = [b for b, k in bays.items() if k == kind]
        if not members:
            continue
        minute = 0
        while sum(min(minute, closed.get(b, minute)) for b in members) < work:
            minute += 1
        bound = max(bound, minute)
    return bound


def schedule(duration, deps, needs, bays, closed, iterations=ITERATIONS, budget=TIME_BUDGET):
    """Start from longest-chain-first, then keep random priority changes that do not hurt.

    The search stops early when it reaches the lower bound or runs out of time.
    """
    rng = random.Random(SEED)
    best_priority = chain_lengths(duration, deps)
    best_plan, best_end = build(best_priority, duration, deps, needs, bays, closed)
    floor = lower_bound(duration, needs, bays, closed, best_priority)
    spread = max(best_priority.values(), default=0) * 0.1
    stop_at = time.monotonic() + budget
    for _ in range(iterations if duration else 0):
        if best_end <= floor or time.monotonic() > stop_at:
            break
        trial = dict(best_priority)
        for t in rng.sample(list(trial), max(1, len(trial) // 20)):
            trial[t] += rng.uniform(-spread, spread)
        plan, end = build(trial, duration, deps, needs, bays, closed)
        if end <= best_end:
            best_priority, best_plan, best_end = trial, plan, end
    return best_plan, best_end


def validate(plan, duration, deps, needs, bays, closed):
    """Check every rule independently of how the plan was built."""
    assert set(plan) == set(duration), "wrong set of tasks"
    used = {b: [] for b in bays}
    for task, (bay, start) in plan.items():
        end = start + duration[task]
        assert isinstance(start, int) and start >= 0, f"bad start: {task}"
        assert bays[bay] == needs[task], f"wrong bay type: {task}"
        assert bay not in closed or end <= closed[bay], f"unavailable bay: {task}"
        for d in deps[task]:
            assert start >= plan[d][1] + duration[d], f"starts before {d}: {task}"
        used[bay].append((start, end))
    for bay, slots in used.items():
        slots.sort()
        for first, second in zip(slots, slots[1:]):
            assert first[1] <= second[0], f"overlap in {bay}"


def main(data_dir, out_dir):
    data = Path(data_dir)
    tasks, duplicates = load_tasks(data / "tasks.csv")
    status = classify(tasks, duplicates)
    runnable = [t for t in tasks if status[t] == "RUNNABLE"]
    duration = {t: int(tasks[t]["duration_min"]) for t in runnable}
    deps = {t: set(tasks[t]["deps"]) for t in runnable}
    needs = {t: tasks[t]["needs"].strip() for t in runnable}
    bays = {r["bay_id"].strip(): r["type"].strip() for r in read_csv(data / "bays.csv")}

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "part4_schedule.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["scenario", "task_id", "bay_id", "start_min"])
        for row in read_csv(data / "scenarios.csv"):
            bay = (row["unavailable_bay"] or "").strip()
            closed = {bay: int(row["from_min"])} if bay else {}
            plan, end = schedule(duration, deps, needs, bays, closed)
            validate(plan, duration, deps, needs, bays, closed)
            for task, (used_bay, start) in sorted(plan.items(), key=lambda p: (p[1][1], p[0])):
                writer.writerow([row["scenario"], task, used_bay, start])
            print(f"{row['scenario']}: last task finishes at minute {end}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])