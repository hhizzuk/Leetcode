"""
#01 Visit Streak  (Medium, health)

A physical-therapy clinic rewards patients for showing up on consecutive days.
You get one patient's check-ins as day numbers (days since they signed up).
The list is unsorted and can contain duplicates (they checked in twice in one day).

Return the length of their longest run of consecutive days.

Input:   days: list of ints (unsorted, duplicates possible)
Output:  int

Constraints: 0 <= len(days) <= 10^5, 0 <= days[i] <= 10^9
Follow-up the interviewer will ask: can you beat O(n log n)?

Example:
    days = [100, 4, 200, 1, 3, 2]  ->  4      (days 1, 2, 3, 4)
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force: sorting and then checking
# Bounds: 
# Triggers:
# Pattern:          because
# Invariant:


def longest_visit_streak(days):
    hashMap = {}

    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([100, 4, 200, 1, 3, 2],), 4),
    (([],), 0),
    (([0, 3, 7, 2, 5, 8, 4, 6, 0, 1],), 9),
    (([5, 5, 5],), 1),
    (([10, 12, 11, 11, 30],), 3),
    (([1_000_000_000, 999_999_999],), 2),
]
NORMALIZE = None


def check(quiet=False):
    return run(longest_visit_streak, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
