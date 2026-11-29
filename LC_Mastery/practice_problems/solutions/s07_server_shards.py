"""
#07 Server Shards: SOLUTION

Pattern:     Binary search on the answer + greedy check
Trigger:     "minimize the maximum" (smallest possible busiest shard).
             Ask: "if the max shard load is X, can I do it with <= k shards?"
             That's a yes/no check, and it's monotonic: if X works, X+1 works too
             (a bigger cap never needs more shards). Pattern: F F F T T T.
Brute force: try every way to cut the list into k pieces -> exponential.
Bounds:      lo = max(loads) (one user can't be split), hi = sum(loads) (one shard).
Check(cap):  greedily pack users into the current shard until the next one would
             go over cap, then start a new shard. Count the shards.
             Greedy is safe here: packing as much as possible into each shard
             never forces you to use more shards later.
Invariant:   the answer is always within [lo, hi].
Complexity:  O(n log(sum)) time, O(1) space.
Also valid:  DP, dp[j][i] = best max load splitting the first i users into j shards,
             O(k * n^2). That's slower, but mentioning it shows range.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p07_server_shards import NORMALIZE, TESTS


def min_max_shard_load(loads, k):
    def shards_needed(cap):
        shards, current = 1, 0
        for load in loads:
            if current + load > cap:       # this user starts a new shard
                shards += 1
                current = load
            else:
                current += load
        return shards

    lo, hi = max(loads), sum(loads)
    while lo < hi:                          # find the first cap that works
        mid = (lo + hi) // 2
        if shards_needed(mid) <= k:
            hi = mid
        else:
            lo = mid + 1
    return lo


def check(quiet=False):
    return run(min_max_shard_load, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
