import java.util.*;

/*
 * PRACTICE PROBLEM: Vacuum Robot
 *
 * A robot vacuum starts at 'S' and must reach the charger 'E'. The room is a grid:
 *   '.' is open floor, '#' is furniture (blocked).
 * Each move goes up, down, left, or right by one cell (no diagonals).
 * Return the FEWEST moves from S to E, or -1 if the charger can't be reached.
 *
 * Example:
 *   S . .
 *   . # .      -> 4 moves
 *   . . E
 *
 * Run: java VacuumRobot.java
 */

/*
    S . #
    # # #   -> -1
    . . E

    S . .
    . E .  -> 2 moves
    . . .

    BF -> Trying all scenarios
    bfs -> find shortest path

 */
class VacuumRobot {

    static int fewestMoves(String[] room) {
        // TODO
        int m = room.length;
        int n = room[0].length();

        boolean[][] seen = new boolean[m][n];
        Deque<int[]> queue = new ArrayDeque<>();
        int[][] dirs = {{1, 0}, {-1, 0}, {0, -1}, {0 , 1}};

        for (int r = 0; r < m; r++) {
            for (int c = 0; c < n; c++) {
                if (room[r].charAt(c) == 'S') {
                    queue.add(new int[]{r, c, 0});
                    seen[r][c] = true;
                    
                }
            }
        }
        while (!queue.isEmpty()) {
            int[] cur = queue.poll();
            int r = cur[0], c = cur[1], dist = cur[2];

            if (room[r].charAt(c) == 'E') {
                return dist;
            }
            for (int[] d: dirs) {
                int nr = r + d[0];
                int nc = c + d[1];

                if (nr < 0 || nr >= m || nc < 0 || nc >= n) {
                    continue;
                }
                if (seen[nr][nc] || room[nr].charAt(nc) == '#') {
                    continue;
                }
                seen[nr][nc] = true;
                queue.add(new int[]{nr, nc, dist + 1});
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        check("example", fewestMoves(new String[]{"S..", ".#.", "..E"}), 4);
        check("walled off", fewestMoves(new String[]{"S#E"}), -1);
        check("next to each other", fewestMoves(new String[]{"SE"}), 1);
        check("go around", fewestMoves(new String[]{"S.#E", "..#.", "...."}), 7);
        check("straight line", fewestMoves(new String[]{"S...E"}), 4);
        check("blocked in a corner", fewestMoves(new String[]{"S#.", "##.", "..E"}), -1);
        // Add your own tests.
    }

    static void check(String name, int got, int expected) {
        System.out.println((got == expected ? "PASS " : "FAIL ") + name + (got == expected ? "" : "  got " + got + ", expected " + expected));
    }
}
