Reading the data (Part 1)

I treat the first occurrence of a task ID as its definition because it establishes the original task entry. I check validation issues in the exact order specified in the assessment brief so that the reported issue is consistent and predictable. For duration validation, I accept only plain positive integer digits; values such as 7.0, -3, and ten are rejected because they do not follow the required format.

Cycles and blocked tasks (Part 2)

A task is classified as CYCLE when following its dependencies through valid tasks eventually leads back to the same task. Tasks that depend directly or indirectly on an invalid or cyclic task are classified as BLOCKED.

Initially, checking dependencies separately from every task was straightforward to understand, but repeated searches could perform the same work many times. I changed the cycle-detection approach to Tarjan's Strongly Connected Components algorithm, which identifies cyclic groups in one graph traversal. This is more efficient for larger dependency graphs, although the implementation needs to maintain discovery indices, low-link values, and a stack.

Timing (Part 3)

The forward pass calculates the earliest start and finish times based on task durations and dependencies. The backward pass calculates the latest times using the overall project finish time. Slack is the difference between the latest and earliest start times. A task with zero slack is considered critical because delaying it can delay the overall finish time.

Scheduling (Part 4)

I chose the longest-remaining-chain-first approach because tasks with longer dependency chains can affect more downstream work. Scheduling them earlier helps reduce the chance of delaying important dependent tasks. I also considered the earliest available matching bay and included gaps in bay schedules rather than checking only the end of the existing schedule.

A bay with a fault or unavailable time is allowed to handle only tasks that finish by that time. I added a separate validator to check the generated schedule instead of relying only on the scheduling algorithm. I also used fixed-seed random priority changes and kept a new schedule only when its finish time was no later than the existing result. This makes the runs repeatable while allowing the search to improve the result.