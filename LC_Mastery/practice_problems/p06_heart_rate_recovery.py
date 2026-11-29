"""
#06 Heart Rate Recovery  (Medium, health)

A wearable records your resting heart rate every morning. For each day, the app
wants to show "days until your resting heart rate was lower than today."

Return a list where answer[i] is the number of days after day i until a reading
that is STRICTLY lower than readings[i]. Use 0 if no later day is lower.

Input:   readings: list of ints (bpm)
Output:  list of ints, same length

Constraints: 0 <= len(readings) <= 10^5, 30 <= readings[i] <= 200

Example:
    readings = [72, 75, 70, 71, 68, 80]  ->  [2, 1, 2, 1, 0, 0]
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def days_until_lower(readings):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([72, 75, 70, 71, 68, 80],), [2, 1, 2, 1, 0, 0]),
    (([60, 60, 60],), [0, 0, 0]),
    (([],), []),
    (([90, 80, 70],), [1, 1, 0]),
    (([65, 70, 75, 60],), [3, 2, 1, 0]),
]
NORMALIZE = None


def check(quiet=False):
    return run(days_until_lower, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
