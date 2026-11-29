"""
#04 Three-Dish Combo  (Medium, cooking)

A meal-kit site sells a 3-course combo: the customer gets exactly three DIFFERENT
dishes from the menu (different positions in the list; two dishes may have the
same calories). The customer enters a calorie target, and the site suggests the
combo whose total is CLOSEST to the target, above or below.

Return that closest total. If two totals are equally close, return the smaller one.

Input:   menu: list of positive ints (calories), NOT sorted
         target: int
Output:  int

Constraints: 3 <= len(menu) <= 3000, 1 <= menu[i] <= 10^4, 1 <= target <= 10^5

Example:
    menu = [300, 100, 500, 200], target = 650  ->  600      (300 + 100 + 200)
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def closest_combo(menu, target):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([300, 100, 500, 200], 650), 600),
    (([100, 200, 300], 1000), 600),
    (([100, 200, 300, 400], 750), 700),
    (([50, 50, 50, 50], 150), 150),
    (([400, 100, 250, 350, 600], 1000), 1000),
]
NORMALIZE = None


def check(quiet=False):
    return run(closest_combo, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
