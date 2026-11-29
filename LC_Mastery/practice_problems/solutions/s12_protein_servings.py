"""
#12 Protein Servings: SOLUTION

Pattern:     1D DP (unbounded knapsack / "coin change")
Trigger:     "MINIMUM number" + choices that can REPEAT + hit an EXACT total.
             Greedy is the tempting wrong answer, and test 1 shows why:
             for 50g, greedy picks 30 + 10 + 10 = 3 servings, but 25 + 25 = 2.
             When greedy fails and smaller targets help solve bigger ones, think DP.
Brute force: try every combination recursively -> exponential. Plain recursion
             recomputes the same remaining target over and over (the waste memo fixes).
State:       dp[t] = fewest servings to hit exactly t grams (inf if impossible).
Transition:  dp[t] = 1 + min(dp[t - s]) over every size s <= t.
Base case:   dp[0] = 0.
Complexity:  O(target * len(sizes)) time, O(target) space.
Compare #13: that one lists EVERY combination, which means backtracking.
             This one wants a single best NUMBER, which means DP.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p12_protein_servings import NORMALIZE, TESTS


def min_servings(sizes, target):
    INF = float("inf")
    dp = [0] + [INF] * target
    for t in range(1, target + 1):
        for s in sizes:
            if s <= t and dp[t - s] + 1 < dp[t]:
                dp[t] = dp[t - s] + 1
    return dp[target] if dp[target] != INF else -1


def check(quiet=False):
    return run(min_servings, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
