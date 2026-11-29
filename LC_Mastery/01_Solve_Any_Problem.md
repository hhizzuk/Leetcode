# How to Solve a Problem You've Never Seen

Two sources combined. The **interview flow** is from Yangshun Tay (ex-Meta Staff, Blind 75). The **MIKE framework** for getting unstuck is from Mike Mroczka and Gayle McDowell (both ex-Google, *Beyond CTCI*). Mroczka: *"This framework isn't revolutionary; it simply spells out what good problem solvers do instinctively."*

---

## Phase 1: Understand (3–5 min). Don't touch code.

1. **Repeat the problem back** in your own words.
2. **Ask 2–3 clarifying questions.** Interview questions are vague on purpose.
   - Sorted? Duplicates? Negatives? Empty input? Can I modify the input?
   - Is this a tree or could it be a graph with cycles?
   - How big is `n`? (This answers half the problem, see the table below.)
3. **Do one small example by hand.** Then a tricky one (duplicates, all the same, size 1).

> If you can't do the example by hand, you don't understand the problem yet. No technique will save you.

## Phase 2: Find the approach (5–10 min). This is MIKE.

### M: Minimally sketch the naive solution
Write the brute force in **indented English**, not code:
```
for each start index
    for each end index
        if window is valid, track the best length
```
Why: it proves you understand the problem, it gives you a fallback answer, and **the waste in the brute force tells you the optimization.**

| Waste you spot in the brute force | Usually fixed by |
|---|---|
| Recomputing the same sum/range over and over | Prefix sums |
| Re-scanning to see "have I seen X?" | Hashmap / set |
| Re-checking overlapping windows | Sliding window |
| Searching a sorted/monotonic space linearly | Binary search |
| Solving the same subproblem again | Memoization → DP |
| Repeatedly finding min/max | Heap, or monotonic stack/deque |

### I: Identify bounds (boundary thinking)
- **Upper bound from constraints.** What's the slowest acceptable solution?
- **Lower bound.** You have to read the input at least once, so usually O(n). Don't chase O(log n) if you must look at every element.

| `n` up to | Target complexity | Think |
|---|---|---|
| ~20 | O(2ⁿ), O(n!) | Backtracking, bitmask |
| ~500 | O(n³) | Triple loop, interval DP |
| ~5,000 | O(n²) | Nested loops, 2D DP |
| ~10⁵–10⁶ | O(n log n) or O(n) | Sort, heap, binary search, two pointers, hashmap |
| ~10⁹+ | O(log n) or O(1) | Binary search on the answer, math |

### K: Keywords and triggers
Clues in the **input, output, constraints, or wording**:

| Trigger | Try |
|---|---|
| Sorted input; pairs/triplets | Two pointers, binary search |
| Min/max value *such that* something is possible | Binary search on the answer |
| Longest/shortest **contiguous** subarray/substring | Sliding window |
| Subarray sum = K, range queries | Prefix sum + hashmap |
| "Next greater/smaller" | Monotonic stack |
| Brackets, nesting, undo | Stack |
| Top K, k-th largest, running median | Heap |
| Overlapping intervals, schedules | Sort by start + sweep |
| All combinations/permutations/subsets | Backtracking |
| Count ways, min cost, "can you reach" with choices | DP |
| Shortest path, unweighted | BFS |
| Shortest path, weighted | Dijkstra |
| Connected groups, "are these linked?" | Union-Find, DFS |
| Dependencies, ordering | Topological sort |
| Prefix matching, word lists | Trie |
| Pairs that cancel, "find the single one" | XOR |
| Grid | BFS/DFS flood fill |
| Tree | DFS: "what does each subtree need to return to its parent?" |

**Warning from Mroczka:** triggers alone become *"I see X, therefore I do Y,"* which breaks on twists. Always cross-check triggers against your bounds. If a trigger says O(n²) but bounds say O(n), drop it.

### E: Employ boosters (when M, I, K all fail)
- **Optimize the brute force:** find the bottleneck line and ask what data structure makes it O(1) or O(log n).
- **Hunt for a property:** draw a bigger example. Is something monotonic? Does sorting help? Is there symmetry?
- **Solve an easier version:** fewer constraints, smaller input, k = 1, a 1D grid. Then extend it.
- **Work backwards** from the output.
- **Throw out the brute force** and try a different family (greedy ↔ DP ↔ graph).

## Phase 3: Code (15–20 min), while talking
- **Get a green light** on the approach first: *"I'm thinking X, O(n log n), sound good?"*
- Clear variable names (`windowStart`, not `i`).
- Top-down: write `main logic` and call helpers; fill helpers after.
- Cutting a corner? Say it: *"In real code I'd validate input here."*

## Phase 4: Verify (5 min). Never say "done" first.
1. Re-read your code as if someone else wrote it. Look for off-by-ones.
2. Trace your small example **line by line**.
3. Edge cases: empty, one element, all duplicates, max values, negatives.
4. State time and space complexity **and which line dominates**.

---

## The understanding test (use after every solve)

From *Beyond CTCI* and similar advice: you understand a solution when you can answer these **without looking**.

1. **What clue in the problem should have told me to use this?** (the trigger)
2. **Why is it correct?** What stays true at every step? (the invariant)
   - Sliding window: *"the window always satisfies the constraint after the shrink loop."*
   - Binary search: *"the answer is always inside [lo, hi]."*
   - Merge intervals: *"after sorting by start, anything overlapping the current interval comes right after it."*
3. **What would break if I changed one constraint?** (unsorted input, negatives, k items instead of 1)

If you can't answer #2, you memorized a procedure. Go back and trace the solution on paper until you can.
