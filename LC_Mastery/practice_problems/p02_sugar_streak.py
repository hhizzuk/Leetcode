"""
#02 Sugar Streak  (Medium, health)

A nutrition app logs how many grams of added sugar a user eats each day.
The user's goal is to stay at or under `limit` grams *in total* across a stretch
of consecutive days. The app wants to celebrate their best run.

Return the length of the longest stretch of consecutive days whose total sugar
is <= limit. Return 0 if there isn't one.

Input:   sugar: list of non-negative ints (grams per day)
         limit: int
Output:  int

Constraints: 0 <= len(sugar) <= 10^5, 0 <= sugar[i] <= 10^4, 0 <= limit <= 10^9

Example:
    sugar = [10, 20, 5, 30, 5, 5], limit = 40  ->  3     ([10, 20, 5] totals 35)
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def longest_streak(sugar, limit):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([10, 20, 5, 30, 5, 5], 40), 3),
    (([50, 60], 40), 0),
    (([0, 0, 0], 0), 3),
    (([], 10), 0),
    (([5, 5, 5, 5], 100), 4),
    (([40, 1, 1, 1, 40], 3), 3),
]
NORMALIZE = None


def check(quiet=False):
    return run(longest_streak, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
