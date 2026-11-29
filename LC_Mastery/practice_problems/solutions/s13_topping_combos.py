"""
#13 Topping Combos: SOLUTION

Pattern:     Backtracking (choose / explore / undo), skipping duplicates
Trigger:     "list EVERY combination" that hits a target. When the output itself
             can be exponential in size, you have to generate it, which means
             backtracking.
             "Don't return duplicates" + repeated prices: sort first, then skip a
             price if it's the same as the previous option AT THE SAME DEPTH.
Brute force: generate all 2^n subsets, keep the ones that sum to credit, and
             dedupe with a set. Correct, but wasteful.
Invariant:   `path` is always sorted and its sum is (credit - remaining). Because
             prices are sorted, once a price exceeds `remaining`, every later one
             does too, so you can stop early.
Complexity:  exponential in the worst case. The sorted cutoff and the duplicate
             skip prune most of it.
Compare #12: that one wants one best NUMBER (DP). This one wants all the options
             themselves (backtracking).
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p13_topping_combos import NORMALIZE, TESTS


def topping_combos(prices, credit):
    prices = sorted(prices)
    combos, path = [], []

    def backtrack(start, remaining):
        if remaining == 0:
            combos.append(path[:])
            return
        for i in range(start, len(prices)):
            if i > start and prices[i] == prices[i - 1]:
                continue                   # same price at the same depth = duplicate combo
            if prices[i] > remaining:
                break                      # sorted, so everything after is too expensive
            path.append(prices[i])         # choose
            backtrack(i + 1, remaining - prices[i])   # explore (i + 1: each topping once)
            path.pop()                     # undo

    backtrack(0, credit)
    return combos


def check(quiet=False):
    return run(topping_combos, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
