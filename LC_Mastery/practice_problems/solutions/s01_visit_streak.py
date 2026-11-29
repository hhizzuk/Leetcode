"""
#01 Visit Streak: SOLUTION

Pattern:     Hash set, starting from the beginning of each run
Trigger:     "consecutive" values (not positions) + unsorted + "beat O(n log n)".
             Sorting would solve it in O(n log n); the follow-up rules that out,
             so think "O(1) lookups": a set.
Brute force: for each day, count upward while day+1 is in the list -> O(n^2)
             (or sort and scan -> O(n log n)).
Key insight: only start counting from a day d where d-1 is NOT in the set. That
             day is the start of a run. Every other day belongs to a run that
             gets counted from its start, so each number is visited at most twice.
Invariant:   every run is counted exactly once, from its smallest day.
Complexity:  O(n) time, O(n) space.
Why not sliding window? Windows are over positions in the list, but the list is
             unsorted, so "consecutive days" aren't next to each other.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p01_visit_streak import NORMALIZE, TESTS


def longest_visit_streak(days):
    seen = set(days)
    best = 0
    for day in seen:
        if day - 1 not in seen:          # day starts a run
            length = 1
            while day + length in seen:
                length += 1
            best = max(best, length)
    return best


def check(quiet=False):
    return run(longest_visit_streak, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
