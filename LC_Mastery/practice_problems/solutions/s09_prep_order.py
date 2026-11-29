"""
#09 Prep Order: SOLUTION

Pattern:     Topological sort (Kahn's algorithm) with a min-heap for ties
Trigger:     "X must happen before Y" + "return an order" + "impossible if circular".
             Dependencies are edges in a directed graph, an order that respects
             them is a topological sort, and a cycle means there's no valid order.
             "Alphabetically smallest when tied" means the ready queue should be
             a min-heap instead of a plain queue.
Brute force: try permutations -> O(n!).
Invariant:   a step goes into `ready` only once ALL of its prerequisites are
             already in the output.
Cycle check: steps in a cycle never reach in-degree 0, so the output comes out
             shorter than the step list.
Complexity:  O((V + E) log V) time, O(V + E) space.
"""
import heapq
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p09_prep_order import NORMALIZE, TESTS


def prep_order(steps, deps):
    unmet = {step: 0 for step in steps}    # in-degree: prerequisites not yet done
    unlocks = {step: [] for step in steps}
    for before, after in deps:
        unlocks[before].append(after)
        unmet[after] += 1

    ready = [step for step in steps if unmet[step] == 0]
    heapq.heapify(ready)
    order = []
    while ready:
        step = heapq.heappop(ready)
        order.append(step)
        for nxt in unlocks[step]:
            unmet[nxt] -= 1
            if unmet[nxt] == 0:
                heapq.heappush(ready, nxt)
    return order if len(order) == len(steps) else []


def check(quiet=False):
    return run(prep_order, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
