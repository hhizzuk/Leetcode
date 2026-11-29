"""
#02 Sugar Streak: SOLUTION

Pattern:     Sliding window (variable size)
Trigger:     "consecutive days" + "longest" + a constraint on the total.
             Values are NON-NEGATIVE, and that's what makes the window work:
             adding a day never lowers the total, so once the window is too big,
             it stays too big until you drop days from the left.
Brute force: every (start, end) pair -> O(n^2) = 10^10 for n = 10^5. Too slow.
Invariant:   after the shrink loop, sugar[left..right] totals <= limit, and it's
             the longest valid window ending at `right`.
Complexity:  O(n) time (each index enters and leaves the window once), O(1) space.
Compare #08: with negative values the window breaks, so you need prefix sums instead.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p02_sugar_streak import NORMALIZE, TESTS


def longest_streak(sugar, limit):
    left = total = best = 0
    for right, grams in enumerate(sugar):
        total += grams
        while total > limit:              # too much sugar: drop days from the left
            total -= sugar[left]
            left += 1
        best = max(best, right - left + 1)
    return best


def check(quiet=False):
    return run(longest_streak, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
