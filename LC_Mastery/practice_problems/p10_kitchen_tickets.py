"""
#10 Kitchen Tickets  (Medium, product backend / cooking)

You're writing the ticket service for a one-chef food truck. Each order is
(arrival_time, cook_time), and an order's ID is its position in the list.

The chef follows these rules:
  - When the chef is free, they look at every order that has arrived
    (arrival_time <= now) and isn't cooked yet, and pick the one with the
    SHORTEST cook_time. Ties go to the smaller order ID.
  - Once started, an order is cooked to completion with no interruptions.
  - If nothing has arrived yet, the chef waits until the next order arrives.
  - The chef can start a new order the moment they finish one.

Return the order IDs in the order they get cooked.

Input:   orders: list of (arrival_time, cook_time) pairs
Output:  list of order IDs

Constraints: 0 <= len(orders) <= 10^5, 1 <= arrival_time, cook_time <= 10^9

Example:
    orders = [(1, 2), (2, 4), (3, 2), (4, 1)]  ->  [0, 2, 3, 1]
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def cooking_order(orders):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([(1, 2), (2, 4), (3, 2), (4, 1)],), [0, 2, 3, 1]),
    (([(7, 10), (7, 12), (7, 5), (7, 4), (7, 2)],), [4, 3, 2, 0, 1]),
    (([(5, 3)],), [0]),
    (([(1, 10), (20, 1), (2, 5)],), [0, 2, 1]),
    (([],), []),
    (([(3, 1), (1, 5), (1, 5)],), [1, 0, 2]),
]
NORMALIZE = None


def check(quiet=False):
    return run(cooking_order, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
