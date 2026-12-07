# AI Usage

## Tools
- **Claude (Anthropic)
- **ChatGPT (OpenAI): Used for understanding the assessment, debugging, technical explanations and production-design documentation.

## What I used them for

- Understanding the assessment requirements and explaining algorithms such as critical path method, cycle detection, topological sorting and greedy scheduling.
- Drafting initial versions of `part1.py` to `part4.py`, the Makefile, `test_depot.py`, `bench.py`, and the initial structure of `NOTES.md` and `README.md`.
- Debugging code, understanding errors and improving implementation logic.
- Understanding performance benchmarking, scheduling constraints and production system design.
- Preparing the production architecture and explanations for charger failure detection, concurrent supervisor edits and scalability.
- Reviewing my documentation and checking written explanations for clarity and errors.

## One thing a tool got wrong, and how I caught it

ChatGPT initially explained the project as a general ride-booking and vehicle allocation application instead of focusing on the actual Depot Night technical assessment.

I caught this by referring back to the original assessment PDF. I clarified that the task was about scheduling dependent depot activities across limited bays. The explanation was then corrected to focus on task dependencies, resource-constrained scheduling, bay allocation and production scalability.

## What I changed or checked myself

- Ran the Python scripts locally and inspected their generated CSV outputs.
- Practised Part 1 task validation and Part 2 dependency classification using the provided assessment data.
- Ran the benchmark script with different input sizes and examined the execution-time results.
- Tested the scheduling implementation and investigated an issue where Part 4 did not produce the expected output for 1,000 tasks.
- Reviewed the task dependencies, scheduling constraints and output formats against the original assessment PDF.
- Reviewed the generated code and documentation to understand the implementation and prepare for the technical discussion.

I used AI tools as development assistance. I reviewed the suggestions and took responsibility for understanding, testing and verifying the final submission.