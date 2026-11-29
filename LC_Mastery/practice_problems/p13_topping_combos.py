"""
#13 Topping Combos  (Medium, cooking / product)

A pizza-builder app has a "use up my credit" button. Given topping prices (some
toppings can cost the same) and a credit amount, list every combination of
toppings whose prices add up to EXACTLY the credit. Each topping can be used at
most once. Toppings with the same price count as the same option, so don't
return duplicate combinations.

Return each combination as a list of prices. Any order is fine (the tests sort them).

Input:   prices: list of positive ints
         credit: int
Output:  list of lists of ints

Constraints: 1 <= len(prices) <= 100, 1 <= prices[i] <= 50, 1 <= credit <= 30

Example:
    prices = [2, 5, 2, 1, 2], credit = 5  ->  [[1, 2, 2], [5]]
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def topping_combos(prices, credit):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([2, 5, 2, 1, 2], 5), [[1, 2, 2], [5]]),
    (([10, 1, 2, 7, 6, 1, 5], 8), [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]),
    (([3], 2), []),
    (([1, 1, 1], 2), [[1, 1]]),
]


def NORMALIZE(combos):
    return sorted(sorted(c) for c in combos)


def check(quiet=False):
    return run(topping_combos, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
