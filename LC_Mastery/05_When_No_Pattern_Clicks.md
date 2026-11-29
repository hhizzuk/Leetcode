# When No Pattern Clicks

This will happen, including in interviews. That's expected. Google picks problems specifically so you *won't* recognize them (Mroczka, ex-Google). The MIKE framework in 01 puts keywords third for a reason: **strong solvers usually find the pattern by working from the brute force, not by spotting it in the wording.**

So the goal isn't "always recognize." It's **having a way forward when you don't.**

---

## In the moment: 6 moves, in order

### 1. Solve a bigger example by hand, and watch what you do
Make an example with about 8 elements and solve it yourself on paper, slowly. Then ask: **what was my brain doing?** That's usually the algorithm.

| While solving by hand, I... | That's... |
|---|---|
| ...kept a running "best so far" while scanning once | Greedy / single pass (Kadane's) |
| ...remembered values I'd already seen | Hashmap / set |
| ...moved a left and a right finger toward each other | Two pointers |
| ...stretched a range, then shrank it from the left | Sliding window |
| ...guessed a number and checked "too big or too small?" | Binary search |
| ...looked back for "the last thing bigger than me" | Monotonic stack |
| ...spread outward from a starting point, level by level | BFS |
| ...tried a choice, hit a dead end, and undid it | Backtracking |
| ...reused answers to smaller versions of the question | DP |
| ...sorted things first so it got easier | Sort + sweep / greedy |

### 2. Write the brute force and find the bottleneck line
Every brute force has one line doing the expensive work. **Say out loud what question that line keeps asking.** The question tells you the data structure:

| The slow line keeps asking... | Use |
|---|---|
| "Have I seen X before?" / "Where is X?" | Hashmap / set → O(1) |
| "What's the sum from i to j?" | Prefix sums → O(1) |
| "What's the smallest/largest right now?" | Heap, or a running min/max |
| "What's the next bigger element?" | Monotonic stack |
| "Is X in this sorted range?" | Binary search → O(log n) |
| "Did I already compute this subproblem?" | Memoization → DP |
| "Are these two connected?" | Union-Find |

### 3. Let `n` rule things out
Use the table in 01. `n ≤ 20` means exponential is fine (backtracking). `n = 10⁵` means you need O(n log n) or better, so anything with nested loops is out. Ruling out approaches is progress.

### 4. Ask what kind of output it wants
Every answer? Backtracking. Count or best value over choices? DP or greedy. Yes/no about connections? Graph. Minimum value that works? Binary search on the answer. (Full list in 01.)

### 5. Make the problem easier, then grow it back
- Make `k = 1`, or the grid 1D, or the input sorted, or the numbers all positive.
- Solve that version. Then ask: **what breaks when I add the constraint back?** The fix for what breaks is often the real solution.

### 6. Talk, and take the brute force if you need to
- Say what you're trying: *"I don't see a pattern yet, so I'm going to brute force it and look for waste."* Interviewers **want** to see this. It's what they're grading.
- Hints from the interviewer are normal, not failure. Take them and keep going.
- A working brute force with a clear explanation of why it's slow scores better than a half-finished optimal one.

---

## Training: make recognition improve over time

Recognition isn't a talent. It comes from **seeing problems, guessing, and getting corrected, over and over**. These drills train exactly that.

### Drill A: diagnose only (15 min, 2×/week). The most important one.
1. Pick 6–8 **unseen** problems from mixed topics. Use NeetCode or LC with tags hidden (LC settings → hide tags).
2. For each, spend **2 minutes max**: read it, then write `Pattern: ___ because ___`. **Don't solve it.**
3. Check against the tags or the first line of the editorial.
4. For every miss, write the clue you missed in `problem_log.md`.

This separates recognition from coding, so you get many guesses per hour instead of one. Track your hit rate. It should climb.

### Drill B: "why not X?"
After solving a problem, name the **two other patterns** it could plausibly have been, and say why each fails.
> *Longest substring without repeats: why not two pointers from both ends? Because the window can be anywhere, not anchored at the ends. Why not DP? There's no overlapping subproblem; one pass with a set is enough.*

This builds the boundaries *between* patterns, and that's where recognition actually goes wrong.

### Drill C: reverse it
Pick a pattern and **write your own problem statement** that needs it. Then change one detail so it needs a *different* pattern. (Sliding window → make it non-contiguous → now it's DP or hashmap.)

### Drill D: re-read your misses
Once a week, read only the "Missed clue" column of `problem_log.md`. Those are your personal triggers, and they're worth more than any cheatsheet.

---

## Why this works

Getting a problem wrong and then finding out the right answer teaches you more than getting it right. Each miss + "what clue should I have seen?" adds one more entry to your library. After enough of them, unseen problems start feeling like ones you've seen, because you've built up the clues, not memorized the answers.
