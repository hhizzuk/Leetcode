"""
#03 Ward Outbreak: SOLUTION

Pattern:     Multi-source BFS on a grid
Trigger:     grid + "spreads to neighbors every hour" + "minimum hours".
             Spreading one step per unit of time from MANY starting points at once
             means BFS, with all sources in the queue at the start. Each BFS
             level is one hour.
Brute force: simulate hour by hour, rescanning the whole grid each hour
             -> O((R*C)^2) in the worst case.
Invariant:   when processing level h, every room in the queue was first infected
             at exactly hour h (BFS reaches each room by the shortest route first).
Complexity:  O(R*C) time and space.
Why not DFS? DFS goes deep along one path. It doesn't model "everyone spreads at
             the same time", so it can't give you the minimum time directly.
Why not BFS from each infected room separately? That's O(k * R * C); one combined
             BFS does it in a single pass.
"""
import pathlib
import sys
from collections import deque

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from _harness import run
from p03_ward_outbreak import NORMALIZE, TESTS


def hours_until_all_exposed(grid):
    rows, cols = len(grid), len(grid[0])
    queue = deque()
    healthy = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                healthy += 1

    hours = 0
    while queue and healthy:
        hours += 1
        for _ in range(len(queue)):        # process exactly one hour's worth
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2        # mark when queued, so no room is queued twice
                    healthy -= 1
                    queue.append((nr, nc))
    return hours if healthy == 0 else -1


def check(quiet=False):
    return run(hours_until_all_exposed, TESTS, NORMALIZE, quiet)


if __name__ == "__main__":
    check()
