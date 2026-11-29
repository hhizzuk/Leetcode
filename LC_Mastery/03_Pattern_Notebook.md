# Pattern Notebook

**Write this yourself, in your own words.** Copied notes are recognition. Notes you wrote are recall. Fill in a section after each pattern block, and rewrite it when your understanding changes.

The first one is filled in as an example of the depth to aim for.

For each pattern:
- **Trigger:** what in a problem statement makes me suspect this?
- **Invariant:** what stays true at every step, and why does that make it correct?
- **Template:** the skeleton, written from memory
- **Gotchas:** bugs I've actually made
- **Problems:** 2–3 I solved cold, plus one variation

---

## Binary Search (example, filled in)

**Trigger:**
- Sorted input, or a "rotated sorted" array.
- *"Minimum X such that ___ works"* / *"maximum X such that ___ works"*: capacity, speed, days, distance.
- Huge `n` or a huge answer range (10⁹) → it has to be O(log n).
- The key test: **can I write `check(x)` that returns true/false, and is it `F F F T T T` (it flips once)?** If yes, binary search applies, sorted array or not.

**Invariant:** the answer is always inside `[lo, hi]`. Each step removes the half that *can't* contain it.

**Template (find first true):**
```python
lo, hi = MIN_POSSIBLE, MAX_POSSIBLE  # hi must be a valid answer
while lo < hi:
    mid = (lo + hi) // 2
    if check(mid):
        hi = mid        # mid works → answer is mid or to the left
    else:
        lo = mid + 1    # mid fails → answer is to the right
return lo
```
Find **last** true: `mid = (lo + hi + 1) // 2`, then `if check(mid): lo = mid` / `else: hi = mid - 1`. Round up, or it loops forever.

For plain sorted arrays, Python has this built in: `bisect.bisect_left(arr, target)` is "first index where `arr[i] >= target`". Know how to write it by hand anyway.

**Gotchas:** using `/` instead of `//`; mixing `while lo <= hi` with `hi = mid` (infinite loop); `hi` not actually a valid answer.

**Problems:** First Bad Version, Search Insert Position, Koko Eating Bananas, Capacity to Ship Packages, Find Min in Rotated Sorted Array. Variation: Split Array Largest Sum.

---

## Two Pointers
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Sliding Window
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Prefix Sum + Hashmap
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Stack / Monotonic Stack
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Linked List (fast/slow, reversal)
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Trees (DFS / BFS / BST)
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Heap / Top-K
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Backtracking
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Graphs: BFS / DFS
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Union-Find
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Topological Sort
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Dynamic Programming
**Trigger:**
**State (what does dp[i] mean, in one sentence?):**
**Transition:**
**Gotchas:**
**Problems:**

## Intervals
**Trigger:**
**Invariant:**
**Template:**
**Gotchas:**
**Problems:**

## Greedy
**Trigger:**
**Why greedy is safe here (exchange argument):**
**Gotchas:**
**Problems:**

## Trie
**Trigger:**
**Template:**
**Problems:**

## Bit Manipulation
**Trigger:**
**Tricks:**
**Problems:**
