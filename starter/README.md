# Depot Night

Depot Night is a task validation, dependency analysis, timing, and scheduling project. It identifies invalid task entries, determines which tasks can run, calculates task timings, and schedules runnable tasks across available depot bays.

## Requirements

- Python 3.9 or newer
- Python standard library only (no external packages required)
- `make` utility

## Project Execution

Run all four parts using a single command:

```bash
make run DATA=./data OUT=./out
```

- `DATA` specifies the directory containing the input CSV files.
- `OUT` specifies the directory where the generated output files are saved.

The input directory must contain:

- `tasks.csv`
- `bays.csv`
- `scenarios.csv`

## Output Files

The program generates the following CSV files in the output directory:

| Output File | Columns |
|---|---|
| `part1_checks.csv` | task_id, issue |
| `part2_status.csv` | task_id, status |
| `part3_timing.csv` | task_id, earliest_start, earliest_finish, slack, critical |
| `part4_schedule.csv` | scenario, task_id, bay_id, start_min |

**Note:** If your system uses `python` instead of `python3`, run:

```bash
make run PYTHON=python DATA=./data OUT=./out
```

## Testing

Run the unit tests using:

```bash
make test
```

## Benchmarking

To measure the execution time of the different project parts, run:

```bash
python bench.py
```

The benchmark script measures the performance of each stage using three input sizes.

## Project Structure

| File | Description |
|---|---|
| `part1.py` | Reads task data and identifies invalid task entries. |
| `part2.py` | Detects dependency cycles using Tarjan's algorithm and identifies blocked tasks. |
| `part3.py` | Calculates earliest start, earliest finish, slack, and critical task information. |
| `part4.py` | Schedules runnable tasks across available bays and validates the generated schedule. |
| `test_depot.py` | Contains unit tests for the project. |
| `bench.py` | Measures the execution time of the project stages. |
| `Makefile` | Provides commands to run and test the project. |
| `NOTES.md` | Contains implementation decisions, production design, and related explanations. |
| `AI_USAGE.md` | Documents the use of AI tools during development. |

## Additional Documentation

Refer to the following files for more information:

- `NOTES.md` – Implementation decisions and production design.
- `AI_USAGE.md` – AI tool usage and development assistance details.