"""
#04 Three-Dish Combo: SOLUTION

Pattern:     Sort + two pointers (fix one dish, two-pointer the other two)
Trigger:     "exactly three" + "total closest to target" + n <= 3000.
             n = 3000 means O(n^3) = 2.7 * 10^10 is out, but O(n^2) = 9 * 10^6 is fine.
             That's "fix one element, solve a pair problem in O(n)".
Brute force: three nested loops -> O(n^3).
Key insight: after sorting, for a fixed first dish i: if the total is too small,
             only moving `lo` right can raise it; if it's too big, only moving `hi`
             left can lower it. Each move discards a pair that can't beat what's
             already been seen.
Invariant:   for fixed i, every (lo, hi) pair that's skipped can't be closer than
             one already checked.
Complexity:  O(n^2) time, O(1) extra space (besides sorting).
Why not a hashmap (like Two Sum)? A hashmap finds EXACT matches. "Closest" needs
             order, and sorting gives you that.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p04_three_dish_combo import NORMALIZE, TESTS


def closest_combo(menu, target):
    menu = sorted(menu)
    best = None
    for i in range(len(menu) - 2):
        lo, hi = i + 1, len(menu) - 1
        while lo < hi:
            total = menu[i] + menu[lo] + menu[hi]
            # closer wins; if equally close, the smaller total wins
            if best is None or (abs(total - target), total) < (abs(best - target), best):
                best = total
            if total < target:
                lo += 1
            elif total > target:
                hi -= 1
            else:
                return total               # exact hit, can't do better
    return best


def check(quiet=False):
    return run(closest_combo, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
