"""
#08 Calorie Balance  (Medium, health)

A fitness app records each day's net calorie balance (calories eaten minus
calories burned). A balance can be positive, negative, or zero.

Count how many stretches of consecutive days have a net balance of EXACTLY k.

Input:   days: list of ints (can be negative)
         k: int
Output:  int (number of stretches)

Constraints: 0 <= len(days) <= 2 * 10^4, -1000 <= days[i] <= 1000, -10^7 <= k <= 10^7

Example:
    days = [1, 2, 3], k = 3  ->  2      ([1, 2] and [3])
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def count_balanced_stretches(days, k):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([1, 1, 1], 2), 2),
    (([1, 2, 3], 3), 2),
    (([200, -200, 200, -200], 0), 4),
    (([], 0), 0),
    (([-100, 100, 0], 0), 3),
    (([5], 5), 1),
    (([5], 3), 0),
]
NORMALIZE = None


def check(quiet=False):
    return run(count_balanced_stretches, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
