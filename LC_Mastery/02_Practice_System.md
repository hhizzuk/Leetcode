# The Practice System

How you practice matters more than how much. Below is what the data and the big-tech engineers agree on.

## What the data says (interviewing.io, 100k+ interviews)

From [Mike Mroczka's analysis](https://interviewing.io/blog/how-well-do-leetcode-ratings-predict-interview-performance). These are correlations, not proof:

- **Volume helps, with diminishing returns around ~500 problems.** Most top performers stopped near there.
- **Hards count about 2× as much as mediums.** 50 hards ≈ +7 points to pass rate, while 50 mediums ≈ +3. Hards make you combine two ideas (DFS + memo, scan + prefix sums), and that's where real understanding comes from.
- **If you're solving mediums quickly, you've stalled.** After about 100 mediums, start mixing in hards.
- **Contest rating didn't predict anything.** Don't chase it.

## The loop for one problem

```
1. Copy problem_template.py                          (1 min)
2. Diagnose: fill in the header BEFORE any code       (5 min)
3. Attempt                                            (until 20–30 min total)
4. Stuck? Look at the APPROACH only, not the code     (then try again)
5. Still stuck at ~45 min? Read the full solution
6. Close the solution. Rewrite it from memory.
7. Answer the 3 understanding-test questions (01 file)
8. Log it in problem_log.md
```

**Timing** from NeetCode (ex-Google): look at the solution after **15–20 min** with no progress. If you can't understand the solution in **45–60 min**, the problem is too far ahead of you, so do an easier one first. Never copy-paste.

**Reading a solution, the right way:** don't ask *"how does this work?"* Ask ***"what clue in the problem should have led me here?"*** Write that clue in the log. That's how recognition gets built.

## Blocks, then mixing

1. **Blocked practice** (learning): 5–8 problems of **one pattern** in a row. Yes, you already know the answer is "sliding window". The block is for building the template and the trigger.
2. **Mixed practice** (the real skill): once you've done a few blocks, do random problems from patterns you've covered. **The first step is always to diagnose: write "Pattern: ___ because ___".** This step is what interviews test, and random grinding never trains it on its own.

## Spaced re-solves (the step most people skip)

A problem you failed, understood, and then **solved cold a week later** is one you own. One you just read about, you'll fail again with different numbers.

| When | What |
|---|---|
| Same day | Rewrite from memory after reading the solution |
| +3 days | Re-solve from scratch, no notes |
| +7 days | Re-solve, timed |
| +21 days | Solve a **variation** instead (change a constraint) |

Put the dates in `problem_log.md`. Fridays are for re-solves.

## Variations (the test for memorizing)

After solving, change one thing and solve again:
- Sorted → unsorted, array → linked list, one answer → all answers
- "Exists?" → "count how many" → "return the minimum"
- O(n) space → O(1) space

If you can adapt, you understood it. If you're lost, you memorized it.

## Track the right number

**Don't track total solved. Track your cold-solve rate per pattern.** The bottom of `problem_log.md` has a table for this. The patterns with the lowest cold rate get next week's block.

## Practice the interview layer separately

Yangshun Tay (ex-Meta Staff): solving the problem isn't the whole score. Communication, testing, and code quality are graded too.

- **Weekly:** one problem, 35 minutes, **out loud**, in a plain editor (no autocomplete, no Run button), testing by tracing by hand.
- **Better:** a mock with a real person (a friend, Pramp, interviewing.io). Thinking out loud is a separate skill, and the only way to get it is to do it.

## A study order that builds on itself

Each one reuses the one before it:

1. Arrays + Hashing
2. Two Pointers → Sliding Window
3. Stack → Monotonic Stack
4. Binary Search (array) → Binary Search on Answer
5. Linked List (fast/slow)
6. Trees (DFS → BFS → BST)
7. Heap / Top-K
8. Backtracking
9. Graphs (BFS/DFS → Union-Find → Topo sort → Dijkstra)
10. 1D DP → 2D DP
11. Intervals, Greedy, Tries, Bit manipulation

Lists to pull problems from: **NeetCode 150/250** or **Grind 75** (Yangshun's). Pick one and stick with it.
