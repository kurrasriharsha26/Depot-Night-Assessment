import unittest

from part1 import check, valid_duration
from part2 import classify, cyclic_tasks
from part3 import timing
from part4 import earliest_slot, lower_bound, schedule, validate


def make(**rows):
    """make(A=(10, ""), B=(5, "A")) builds tasks the way load_tasks does."""
    return {
        name: {"duration_min": str(length), "deps": deps.split("|") if deps else []}
        for name, (length, deps) in rows.items()
    }


class DepotTests(unittest.TestCase):
    def test_durations(self):
        self.assertTrue(valid_duration("7"))
        for bad in ["0", "-1", "2.5", "ten", "", None]:
            self.assertFalse(valid_duration(bad), bad)

    def test_first_issue_wins(self):
        tasks = make(A=("ten", "A"), B=(5, "B|Z"), C=(5, "Z"))
        self.assertEqual(check("A", tasks, set()), "BAD_DURATION")
        self.assertEqual(check("B", tasks, set()), "SELF_DEPENDENCY")
        self.assertEqual(check("C", tasks, {"C"}), "UNKNOWN_DEPENDENCY")

    def test_cycle_and_blocked(self):
        tasks = make(A=(1, "B"), B=(1, "A"), C=(1, "A"), D=(1, ""))
        self.assertEqual(
            classify(tasks, set()),
            {"A": "CYCLE", "B": "CYCLE", "C": "BLOCKED", "D": "RUNNABLE"},
        )

    def test_cyclic_tasks_finds_only_cycles(self):
        graph = {"A": ["B"], "B": ["C"], "C": ["A"], "D": ["A"], "E": []}
        self.assertEqual(cyclic_tasks(graph), {"A", "B", "C"})

    def test_long_chain_does_not_hit_recursion_limit(self):
        graph = {i: [i - 1] if i else [] for i in range(20000)}
        self.assertEqual(cyclic_tasks(graph), set())

    def test_lower_bound(self):
        duration = {"A": 10, "B": 10, "C": 10}
        needs = {t: "charger" for t in duration}
        bays = {"B1": "charger", "B2": "charger"}
        chains = {t: 10 for t in duration}
        self.assertEqual(lower_bound(duration, needs, bays, {}, chains), 15)
        self.assertEqual(lower_bound(duration, needs, bays, {"B1": 0}, chains), 30)

    def test_slack(self):
        tasks = make(A=(10, ""), B=(3, ""), C=(5, "A|B"))
        self.assertEqual(
            timing(tasks, set()),
            [["A", 0, 10, 0, 1], ["B", 0, 3, 7, 0], ["C", 10, 15, 0, 1]],
        )

    def test_slot_respects_gaps_and_closing_time(self):
        busy = [(10, 20)]
        self.assertEqual(earliest_slot(busy, 0, 10, None), 0)
        self.assertEqual(earliest_slot(busy, 0, 11, None), 20)
        self.assertIsNone(earliest_slot(busy, 0, 11, 30))

    def test_schedule_avoids_closed_bay(self):
        duration = {"A": 10, "B": 10}
        deps = {"A": set(), "B": set()}
        needs = {"A": "charger", "B": "charger"}
        bays = {"B1": "charger", "B2": "charger"}
        closed = {"B1": 0}
        plan, end = schedule(duration, deps, needs, bays, closed, iterations=10)
        validate(plan, duration, deps, needs, bays, closed)
        self.assertEqual(end, 20)

    def test_validator_rejects_overlap(self):
        with self.assertRaises(AssertionError):
            validate(
                {"A": ("B1", 0), "B": ("B1", 5)},
                {"A": 10, "B": 10},
                {"A": set(), "B": set()},
                {"A": "charger", "B": "charger"},
                {"B1": "charger"},
                {},
            )


if __name__ == "__main__":
    unittest.main()
