"""
#03 Ward Outbreak  (Medium, health)

Infection control wants a worst-case timeline for a hospital floor, shown as a grid of rooms:
    0 = empty room
    1 = room with a healthy patient
    2 = room with an infected patient

Every hour, each infected patient infects patients in the rooms directly
up/down/left/right (not diagonal). Infection can't pass through empty rooms.

Return the minimum number of hours until no healthy patients remain.
Return -1 if some patient can never be reached.
If there are no healthy patients at the start, return 0.

Input:   grid: list of lists of 0/1/2 (you may modify it)
Output:  int

Constraints: 1 <= rows, cols <= 300

Example:
    [[2, 1, 1],
     [1, 1, 0],
     [0, 1, 1]]   ->  4
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def hours_until_all_exposed(grid):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([[2, 1, 1], [1, 1, 0], [0, 1, 1]],), 4),
    (([[2, 1, 1], [0, 1, 1], [1, 0, 1]],), -1),
    (([[0, 2]],), 0),
    (([[1]],), -1),
    (([[0]],), 0),
    (([[2, 1, 1, 1, 2]],), 2),
]
NORMALIZE = None


def check(quiet=False):
    return run(hours_until_all_exposed, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
