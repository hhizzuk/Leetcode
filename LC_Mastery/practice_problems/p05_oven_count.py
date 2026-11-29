"""
#05 Oven Count  (Medium, cooking / backend)

A bakery's scheduling service receives baking jobs as (start, end) times in minutes.
Each job needs one oven to itself during [start, end). An oven freed at minute t
can start another job at minute t.

Return the minimum number of ovens needed so every job runs at its scheduled time.

Input:   jobs: list of (start, end) tuples, in no particular order
Output:  int

Constraints: 0 <= len(jobs) <= 10^5, 0 <= start < end <= 10^9

Example:
    jobs = [(0, 30), (5, 10), (15, 20)]  ->  2
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def min_ovens(jobs):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([(0, 30), (5, 10), (15, 20)],), 2),
    (([(7, 10), (2, 4)],), 1),
    (([(1, 5), (5, 10)],), 1),
    (([],), 0),
    (([(0, 10), (0, 10), (0, 10)],), 3),
    (([(1, 10), (2, 3), (4, 5), (6, 7), (2, 8)],), 3),
]
NORMALIZE = None


def check(quiet=False):
    return run(min_ovens, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
