import csv
import sys
from pathlib import Path


def load_tasks(path):
    """Return {task_id: first row} and the set of ids that appear more than once."""
    tasks, duplicates = {}, set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            task_id = row["task_id"].strip()
            if task_id in tasks:
                duplicates.add(task_id)
                continue
            deps = (row["depends_on"] or "").split("|")
            row["deps"] = [d.strip() for d in deps if d.strip()]
            tasks[task_id] = row
    return tasks, duplicates


def valid_duration(text):
    text = (text or "").strip()
    return text.isascii() and text.isdigit() and int(text) > 0


def check(task_id, tasks, duplicates):
    """Return the first issue that applies, in the order given in the brief."""
    task = tasks[task_id]
    if not valid_duration(task["duration_min"]):
        return "BAD_DURATION"
    if task_id in task["deps"]:
        return "SELF_DEPENDENCY"
    if any(d not in tasks for d in task["deps"]):
        return "UNKNOWN_DEPENDENCY"
    if task_id in duplicates:
        return "DUPLICATE"
    return "OK"


def main(data_dir, out_dir):
    tasks, duplicates = load_tasks(Path(data_dir) / "tasks.csv")
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / "part1_checks.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["task_id", "issue"])
        for task_id in tasks:
            writer.writerow([task_id, check(task_id, tasks, duplicates)])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])