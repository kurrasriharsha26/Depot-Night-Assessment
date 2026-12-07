# Depot Night – Assessment Solution

## Overview
This project implements a task validation and scheduling solution for the Depot Night assessment using Python.

The solution is divided into four parts:

1. **Part 1 – Task Validation:** Validates task input data and identifies invalid entries.
2. **Part 2 – Task Classification:** Classifies tasks into `INVALID`, `CYCLE`, `BLOCKED`, and `RUNNABLE` categories.
3. **Part 3 – Timing Analysis:** Calculates earliest start time, finish time, slack, and critical path information.
4. **Part 4 – Task Scheduling:** Schedules runnable tasks across available bays while considering dependencies, bay requirements, availability, and different scenarios.

## Technology Used
- Python
- CSV
- Standard Python libraries
- Make

## Project Structure

```text
SE2_Depot_Night/
│
├── data/
│   ├── bays.csv
│   ├── scenarios.csv
│   └── tasks.csv
│
├── out/
│
├── part1.py
├── part2.py
├── part3.py
├── part4.py
├── test_depot.py
├── benchmark.py
├── Makefile
├── README.md
├── NOTES.md
└── AI_USAGE.md
```

## Requirements
- Python 3.9 or above
- GNU Make

## How to Run

Open the terminal in the project directory and execute:

```bash
make run DATA=./data OUT=./out
```

This single command executes all four parts and generates the output files.

## Generated Output Files

| File | Description |
|---|---|
| `part1_checks.csv` | Task validation results |
| `part2_status.csv` | Task classification results |
| `part3_timing.csv` | Task timing analysis |
| `part4_schedule.csv` | Final task scheduling results |

## Run Unit Tests

```bash
python -m unittest -v
```

## Run Benchmark

```bash
python benchmark.py
```

## Author
Depot Night Assessment – Software Development Intern
