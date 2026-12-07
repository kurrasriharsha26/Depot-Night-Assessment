import csv
import sys
from pathlib import Path

from part1 import check, load_tasks

INVALID_ISSUES = {"BAD_DURATION", "SELF_DEPENDENCY", "UNKNOWN_DEPENDENCY"}


def cyclic_tasks(graph):
    """Tasks that sit on a cycle, using Tarjan's strongly connected components.

    Written with an explicit stack so a long chain cannot hit Python's recursion limit.
    Runs in time proportional to tasks plus dependencies.
    """
    index, low, on_stack, stack = {}, {}, set(), []
    found = set()
    counter = 0
    for root in graph:
        if root in index:
            continue
        index[root] = low[root] = counter
        counter += 1
        stack.append(root)
        on_stack.add(root)
        work = [(root, iter(graph[root]))]
        while work:
            node, children = work[-1]
            advanced = False
            for child in children:
                if child not in index:
                    index[child] = low[child] = counter
                    counter += 1
                    stack.append(child)
                    on_stack.add(child)
                    work.append((child, iter(graph[child])))
                    advanced = True
                    break
                if child in on_stack:
                    low[node] = min(low[node], index[child])
            if advanced:
                continue
            work.pop()
            if work:
                parent = work[-1][0]
                low[parent] = min(low[parent], low[node])
            if low[node] == index[node]:
                group = []
                while True:
                    member = stack.pop()
                    on_stack.discard(member)
                    group.append(member)
                    if member == node:
                        break
                if len(group) > 1:  # self-dependencies are INVALID, so never reach here
                    found.update(group)
    return found


def classify(tasks, duplicates):
    invalid = {t for t in tasks if check(t, tasks, duplicates) in INVALID_ISSUES}

    # Dependencies between valid tasks only, used to find cycles.
    graph = {
        t: [d for d in tasks[t]["deps"] if d not in invalid]
        for t in tasks if t not in invalid
    }
    in_cycle = cyclic_tasks(graph)

    # Reverse edges: for each task, who is waiting for it?
    dependents = {t: [] for t in tasks}
    for t in graph:
        for d in tasks[t]["deps"]:
            dependents[d].append(t)

    # Everything downstream of an invalid or cyclic task is blocked.
    blocked = set()
    stack = list(invalid | in_cycle)
    while stack:
        for nxt in dependents[stack.pop()]:
            if nxt not in blocked:
                blocked.add(nxt)
                stack.append(nxt)

    status = {}
    for t in tasks:
        if t in invalid:
            status[t] = "INVALID"
        elif t in in_cycle:
            status[t] = "CYCLE"
        elif t in blocked:
            status[t] = "BLOCKED"
        else:
            status[t] = "RUNNABLE"
    return status


def main(data_dir, out_dir):
    tasks, duplicates = load_tasks(Path(data_dir) / "tasks.csv")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "part2_status.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["task_id", "status"])
        writer.writerows(classify(tasks, duplicates).items())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])