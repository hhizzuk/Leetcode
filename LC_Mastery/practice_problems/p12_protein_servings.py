"""
#12 Protein Servings  (Medium, health / cooking)

A meal-planning app knows how many grams of protein each serving option gives
(e.g. a scoop of powder = 25g, a chicken breast = 30g). The user wants to hit
EXACTLY `target` grams using as few servings as possible. Any option can be used
any number of times.

Return the minimum number of servings, or -1 if hitting the target exactly is impossible.

Input:   sizes: list of positive ints (grams per serving option)
         target: int
Output:  int

Constraints: 1 <= len(sizes) <= 12, 1 <= sizes[i] <= 100, 0 <= target <= 10^4

Example:
    sizes = [10, 25, 30], target = 50  ->  2      (25 + 25)
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def min_servings(sizes, target):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([10, 25, 30], 50), 2),
    (([7], 20), -1),
    (([5, 3], 0), 0),
    (([1, 5, 12], 16), 4),
    (([2, 4], 7), -1),
    (([3, 7], 13), 3),
]
NORMALIZE = None


def check(quiet=False):
    return run(min_servings, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
