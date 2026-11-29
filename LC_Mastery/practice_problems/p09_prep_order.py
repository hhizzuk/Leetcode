"""
#09 Prep Order  (Medium, cooking)

A recipe app turns a recipe into a step-by-step checklist. Some steps must happen
before others: (before, after) means `before` must be finished before `after` starts.

Return an order to do every step that respects all the rules. When more than one
step is ready at the same time, do the alphabetically smallest one first (so the
answer is unique). If the rules are impossible (circular), return [].

Input:   steps: list of unique step names
         deps: list of (before, after) pairs; every name appears in steps
Output:  list of step names

Constraints: 1 <= len(steps) <= 10^4, 0 <= len(deps) <= 10^5

Example:
    steps = ["toast", "butter"], deps = [("toast", "butter")]  ->  ["toast", "butter"]
"""
from _harness import run

# ---- Diagnose BEFORE coding ----
# Brute force:
# Bounds:
# Triggers:
# Pattern:          because
# Invariant:


def prep_order(steps, deps):
    pass  # your code here


# ---- tests (don't edit) ----
TESTS = [
    ((["toast", "butter"], [("toast", "butter")]), ["toast", "butter"]),
    ((["boil water", "chop onion", "cook pasta", "make sauce", "serve"],
      [("boil water", "cook pasta"), ("chop onion", "make sauce"),
       ("cook pasta", "serve"), ("make sauce", "serve")]),
     ["boil water", "chop onion", "cook pasta", "make sauce", "serve"]),
    ((["a", "b"], [("a", "b"), ("b", "a")]), []),
    ((["c", "b", "a"], []), ["a", "b", "c"]),
    ((["mix", "bake", "cool", "frost"], [("mix", "bake"), ("bake", "cool"), ("cool", "frost"), ("frost", "mix")]), []),
]
NORMALIZE = None


def check(quiet=False):
    return run(prep_order, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
