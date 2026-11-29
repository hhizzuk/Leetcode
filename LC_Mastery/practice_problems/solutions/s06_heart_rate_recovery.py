"""
#06 Heart Rate Recovery: SOLUTION

Pattern:     Monotonic stack ("next smaller element")
Trigger:     "for each day, how long until a later value is lower/higher".
             "For each element, find the NEXT element that's bigger or smaller"
             is the monotonic stack trigger.
Brute force: for each day, scan forward until a lower reading -> O(n^2) = 10^10. Too slow.
Invariant:   the stack holds days still waiting for a lower reading, and their
             readings never decrease from bottom to top. So today's reading
             resolves a run of days at the top of the stack, and you stop at the
             first one it doesn't beat.
Complexity:  O(n) time (each day is pushed and popped once), O(n) space.
Why not two pointers / sliding window? There's no window. Each day needs its own
             "next lower" answer, and those answers can point anywhere ahead.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p06_heart_rate_recovery import NORMALIZE, TESTS


def days_until_lower(readings):
    answer = [0] * len(readings)
    waiting = []                           # indices of days without a lower reading yet
    for today, bpm in enumerate(readings):
        while waiting and bpm < readings[waiting[-1]]:
            day = waiting.pop()
            answer[day] = today - day
        waiting.append(today)
    return answer


def check(quiet=False):
    return run(days_until_lower, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
