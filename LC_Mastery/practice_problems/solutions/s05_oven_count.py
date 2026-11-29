"""
#05 Oven Count: SOLUTION

Pattern:     Intervals: sort by start + min-heap of end times
Trigger:     (start, end) pairs + "minimum number of ovens/rooms/servers".
             The answer is the largest number of jobs running at the same time.
Brute force: for every minute, count active jobs. But times go up to 10^9, so
             that's impossible. Comparing every pair of jobs is O(n^2).
Invariant:   the heap holds the end times of ovens currently in use. Its top is
             the oven that frees up soonest. If that oven is free by this job's
             start, reuse it; otherwise you need a new one.
Complexity:  O(n log n) time, O(n) space.
Alternative: sweep line. Turn each job into (start, +1) and (end, -1), sort with
             ends before starts at equal times, and track the running max.
"""
import heapq
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p05_oven_count import NORMALIZE, TESTS


def min_ovens(jobs):
    busy_until = []                        # min-heap of end times
    for start, end in sorted(jobs):
        if busy_until and busy_until[0] <= start:
            heapq.heapreplace(busy_until, end)   # reuse the oven that freed up
        else:
            heapq.heappush(busy_until, end)      # need another oven
    return len(busy_until)


def check(quiet=False):
    return run(min_ovens, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
