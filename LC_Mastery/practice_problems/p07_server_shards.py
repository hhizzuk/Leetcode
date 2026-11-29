"""
#07 Server Shards  (Hard, backend)

Your users table is sorted by user ID, and loads[i] is the requests/sec coming
from user i. You need to split users into AT MOST k shards. Each shard must be a
contiguous range of user IDs (you can't reorder users). Every shard runs on the
same server size, and that size is set by the busiest shard.

Return the smallest possible load of the busiest shard.

Input:   loads: list of non-negative ints
         k: int
Output:  int

Constraints: 1 <= len(loads) <= 1000, 0 <= loads[i] <= 10^6, 1 <= k <= min(50, len(loads))

Example:
    loads = [7, 2, 5, 10, 8], k = 2  ->  18      ([7, 2, 5] = 14 and [10, 8] = 18)
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def min_max_shard_load(loads, k):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([7, 2, 5, 10, 8], 2), 18),
    (([1, 2, 3, 4, 5], 2), 9),
    (([1, 4, 4], 3), 4),
    (([10], 1), 10),
    (([1, 1, 1, 1], 4), 1),
    (([0, 0, 0], 2), 0),
]
NORMALIZE = None


def check(quiet=False):
    return run(min_max_shard_load, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
