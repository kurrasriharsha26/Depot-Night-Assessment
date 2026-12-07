
import csv
import sys
import time
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent

SIZES = [100, 1000, 5000]

BAYS = [
    ("B1", "charger"),
    ("B2", "charger"),
    ("B3", "charger"),
    ("B4", "charger"),
    ("B5", "charger"),
    ("B6", "charger"),
    ("B7", "charger"),
    ("B8", "workshop"),
    ("B9", "workshop"),
    ("B10", "workshop"),
    ("B11", "washbay"),
    ("B12", "washbay"),
    ("B13", "washbay")
]


def write_csv(path, headers, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)


def generate_dataset(size):

    data_dir = ROOT / "benchmark_data" / str(size)
    output_dir = ROOT / "benchmark_outputs" / str(size)

    data_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    task_rows = []

    needs_types = ["charger", "workshop", "washbay"]

    # Create groups of 20 tasks.
    # Each group has a dependency chain.
    for i in range(1, size + 1):

        task_id = f"T{i:05d}"

        duration = 5 + (i % 11)
        needs = needs_types[i % 3]

        # First task in each group has no dependency.
        # Other tasks depend on the previous task.
        if (i - 1) % 20 == 0:
            dependency = ""
        else:
            dependency = f"T{i-1:05d}"

        task_rows.append([
            task_id,
            duration,
            needs,
            dependency
        ])

    write_csv(
        data_dir / "tasks.csv",
        ["task_id", "duration_min", "needs", "depends_on"],
        task_rows
    )

    write_csv(
        data_dir / "bays.csv",
        ["bay_id", "type"],
        BAYS
    )

    write_csv(
        data_dir / "scenarios.csv",
        ["scenario", "unavailable_bay", "from_min"],
        [
            ["NORMAL", "", ""],
            ["BAY_FAULT", "B1", "600"],
            ["BAY_CLOSED", "B2", "0"]
        ]
    )

    return data_dir, output_dir


def run_part(part, data_dir, output_dir):

    command = [
        sys.executable,
        str(ROOT / f"part{part}.py"),
        str(data_dir),
        str(output_dir)
    ]

    start = time.perf_counter()

    result = subprocess.run(
        command,
        cwd=ROOT,
        capture_output=True,
        text=True
    )

    elapsed = time.perf_counter() - start

    if result.returncode != 0:
        print(f"\nPart {part} failed!")
        print(result.stdout)
        print(result.stderr)
        raise RuntimeError(f"Part {part} failed.")

    return round(elapsed, 4)


def main():

    results = []

    for size in SIZES:

        print(f"\nBenchmarking {size} tasks...")

        data_dir, output_dir = generate_dataset(size)

        timings = {}

        for part in range(1, 5):

            elapsed = run_part(
                part,
                data_dir,
                output_dir
            )

            timings[f"part{part}_seconds"] = elapsed

            print(
                f"Part {part}: {elapsed} seconds"
            )

        total = sum(timings.values())

        print("Total:", round(total, 4), "seconds")

        results.append([
            size,
            timings["part1_seconds"],
            timings["part2_seconds"],
            timings["part3_seconds"],
            timings["part4_seconds"],
            round(total, 4)
        ])

    output_file = ROOT / "benchmark_results.csv"

    write_csv(
        output_file,
        [
            "task_count",
            "part1_seconds",
            "part2_seconds",
            "part3_seconds",
            "part4_seconds",
            "total_seconds"
        ],
        results
    )

    print("\nBenchmark completed!")
    print("Results saved to:", output_file)


if __name__ == "__main__":
    main()
