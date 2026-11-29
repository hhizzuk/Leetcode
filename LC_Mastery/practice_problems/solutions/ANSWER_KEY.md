# Answer Key

**Spoilers.** Only open this after you've written your own `Pattern: ___ because ___` for a problem.

Each solution file has the full reasoning: trigger, brute force, invariant, and "why not X?".

| # | Problem | Pattern | The clue in the statement |
|---|---|---|---|
| 01 | Visit Streak | Hash set (start counting at the beginning of each run) | "consecutive" values + unsorted + beat O(n log n) |
| 02 | Sugar Streak | Sliding window | "consecutive days" + "longest" + non-negative values |
| 03 | Ward Outbreak | Multi-source BFS | grid + "spreads to neighbors each hour" + "minimum hours" |
| 04 | Three-Dish Combo | Sort + two pointers | "exactly three" + "closest to target" + n ≤ 3000 (O(n²) is OK) |
| 05 | Oven Count | Intervals: sort + min-heap | (start, end) jobs + "minimum number of ovens" |
| 06 | Heart Rate Recovery | Monotonic stack | "for each day, days until a lower value" |
| 07 | Server Shards | Binary search on the answer | "minimize the maximum" + check(X) is monotonic |
| 08 | Calorie Balance | Prefix sum + hashmap | "consecutive" + "exactly k" + **negative values** |
| 09 | Prep Order | Topological sort (heap for ties) | "must happen before" + "impossible if circular" |
| 10 | Kitchen Tickets | Sort + min-heap simulation | "repeatedly pick the shortest among what's arrived" |
| 11 | Patient Linking | Union-Find | "share an identifier directly or through a chain" + "how many" |
| 12 | Protein Servings | 1D DP (coin change) | "minimum number" + repeatable choices + exact total; greedy fails |
| 13 | Topping Combos | Backtracking + skip duplicates | "list every combination" + "no duplicates" |

## Pairs to study side by side

- **#02 vs #08:** both are "consecutive days with a sum condition". Non-negative values → sliding window. Negative values → prefix sums. *The constraints decide the pattern, not the story.*
- **#12 vs #13:** both are "pick items to hit a total". Want one best number → DP. Want every option → backtracking.
- **#05 vs #10:** both use a heap over time. In #05 the heap tracks *when resources free up*; in #10 it tracks *what's available to pick next*.
- **#03 vs #11:** both are about groups spreading or connecting. Need a *time/distance* → BFS. Need only *which group* → Union-Find.

## Real LeetCode problems these mirror (for after you've solved them)

01 → LC 128 · 02 → LC 209 (similar) · 03 → LC 994 · 04 → LC 16 · 05 → LC 253 · 06 → LC 739 (flipped) · 07 → LC 410 · 08 → LC 560 · 09 → LC 210 · 10 → LC 1834 · 11 → LC 721 (similar) · 12 → LC 322 · 13 → LC 40
