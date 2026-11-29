"""
#10 Kitchen Tickets: SOLUTION

Pattern:     Simulation with sort + min-heap
Trigger:     "repeatedly pick the shortest/smallest among what's available NOW",
             and the set of available items changes over time.
             "Repeatedly take the min from a changing set" points to a heap.
             Items arriving over time point to sorting by arrival and adding them
             to the heap as the clock passes their arrival time.
Brute force: each time the chef is free, scan all orders for the best one
             -> O(n^2) = 10^10. Too slow.
Invariant:   the heap holds exactly the orders that have arrived and aren't cooked,
             keyed by (cook_time, id), so the top is always the chef's next pick.
Gotcha:      if the heap is empty, jump the clock forward to the next arrival
             instead of ticking one minute at a time (times go up to 10^9).
Complexity:  O(n log n) time, O(n) space.
"""
import heapq
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p10_kitchen_tickets import NORMALIZE, TESTS


def cooking_order(orders):
    by_arrival = sorted(range(len(orders)), key=lambda i: orders[i][0])
    waiting = []                           # (cook_time, order_id)
    result = []
    now = nxt = 0
    while len(result) < len(orders):
        if not waiting and now < orders[by_arrival[nxt]][0]:
            now = orders[by_arrival[nxt]][0]        # chef idles until the next order
        while nxt < len(orders) and orders[by_arrival[nxt]][0] <= now:
            order_id = by_arrival[nxt]
            heapq.heappush(waiting, (orders[order_id][1], order_id))
            nxt += 1
        cook_time, order_id = heapq.heappop(waiting)
        now += cook_time
        result.append(order_id)
    return result


def check(quiet=False):
    return run(cooking_order, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
