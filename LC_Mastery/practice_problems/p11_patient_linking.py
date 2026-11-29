"""
#11 Patient Linking  (Medium, health backend)

A clinic merged three old systems, and the same patient now shows up as several
records. Each record has an ID and a list of identifiers (emails, phone numbers,
insurance IDs). Two records belong to the same patient if they share any
identifier, either directly or through a chain of other records
(r1 shares with r2, r2 shares with r3, so r1, r2 and r3 are all one patient).

Return the number of unique patients.

Input:   records: list of (record_id, identifiers) pairs
Output:  int

Constraints: 0 <= len(records) <= 10^4, each record has 0 to 10 identifiers

Example:
    records = [("r1", ["a@x.com", "555-0101"]),
               ("r2", ["555-0101"]),
               ("r3", ["b@y.com"])]           ->  2
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def count_patients(records):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    (([("r1", ["a@x.com", "555-0101"]), ("r2", ["555-0101"]), ("r3", ["b@y.com"])],), 2),
    (([("r1", ["a@x.com", "555-0101"]), ("r2", ["555-0101"]), ("r3", ["b@y.com"]),
       ("r4", ["b@y.com", "c@z.com"]), ("r5", ["d@w.com"])],), 3),
    (([("r1", ["a"]), ("r2", ["a", "b"]), ("r3", ["b", "c"]), ("r4", ["c"])],), 1),
    (([],), 0),
    (([("r1", [])],), 1),
    (([("r1", ["x"]), ("r2", ["y"]), ("r3", ["x", "y"])],), 1),
]
NORMALIZE = None


def check(quiet=False):
    return run(count_patients, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
