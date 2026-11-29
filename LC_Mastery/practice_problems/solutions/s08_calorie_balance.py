"""
#08 Calorie Balance: SOLUTION

Pattern:     Prefix sums + hashmap of counts
Trigger:     "consecutive days" + "sum EXACTLY k" + values can be NEGATIVE.
             Negatives are the clue that this ISN'T a sliding window (compare #02).
Brute force: every (start, end) pair -> O(n^2) = 4 * 10^8. Too slow.
Key insight: sum(days[j+1..i]) = prefix[i] - prefix[j]. So a stretch ending at i
             sums to k exactly when some earlier prefix equals prefix[i] - k.
             Count how many earlier prefixes have that value.
Invariant:   `seen[p]` = how many prefixes before the current day equal p.
             Starting with seen[0] = 1 handles stretches that begin on day 0.
Complexity:  O(n) time, O(n) space.
Why not sliding window? With negatives, adding a day can LOWER the total, so
             "shrink when too big" stops being correct. You can't tell which
             direction to move.
"""
import pathlib
import sys
from collections import defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p08_calorie_balance import NORMALIZE, TESTS


def count_balanced_stretches(days, k):
    seen = defaultdict(int)
    seen[0] = 1                            # the empty prefix before day 0
    prefix = count = 0
    for balance in days:
        prefix += balance
        count += seen[prefix - k]          # stretches ending today that sum to k
        seen[prefix] += 1
    return count


def check(quiet=False):
    return run(count_balanced_stretches, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
